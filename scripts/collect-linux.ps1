param(
    [Parameter(Mandatory = $true)]
    [string]$HostName,

    [Parameter(Mandatory = $true)]
    [string]$User,

    [string]$OutDir = "captures/linux",
    [string]$SshCredential = $env:ITPP130B_SSH_CREDENTIAL,
    [string]$HostKey = $env:ITPP130B_SSH_HOSTKEY
)

if (-not $SshCredential) {
    $secure = Read-Host "SSH credential for $User@$HostName" -AsSecureString
    $bstr = [Runtime.InteropServices.Marshal]::SecureStringToBSTR($secure)
    try {
        $SshCredential = [Runtime.InteropServices.Marshal]::PtrToStringAuto($bstr)
    }
    finally {
        [Runtime.InteropServices.Marshal]::ZeroFreeBSTR($bstr)
    }
}

New-Item -ItemType Directory -Force $OutDir | Out-Null

$remote = "$User@$HostName"
$hostKeyArgs = @()
if ($HostKey) {
    $hostKeyArgs = @("-hostkey", $HostKey)
}

$script = @'
set -u
out=/tmp/itpp130b-capture
rm -rf "$out"
mkdir -p "$out"

run() {
  name="$1"
  shift
  {
    printf '$ %s\n' "$*"
    "$@"
    printf '\nexit=%s\n' "$?"
  } > "$out/$name" 2>&1 || true
}

run 10-lsusb.txt lsusb
run 11-lsusb-tree.txt lsusb -t
run 12-lsusb-verbose.txt lsusb -v -d 5958:0130
run 13-usb-devices.txt sh -c 'usb-devices | sed -n "/Vendor=5958 ProdID=0130/,+12p"'
run 14-devnodes.txt sh -c 'ls -l /dev/usb /dev/lp* 2>/dev/null || true'
run 20-dmesg-usb.txt sh -c 'dmesg | grep -iE "usb|printer|lp|usblp|5958|0130|ITPP" | tail -300'
run 30-cups-status.txt sh -c 'lpstat -v -p -d 2>&1 || true; (command -v lpinfo >/dev/null && lpinfo -v 2>&1) || true'
run 40-packages.txt sh -c 'dpkg -l | grep -Ei "cups|printer|gutenprint|raster|libusb|usbutils|python3-usb" || true'
printf '%s\n' "$out"
'@

$b64 = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes($script))

plink -ssh $remote -pw $SshCredential -batch @hostKeyArgs "base64 -d >/tmp/collect-itpp130b.sh <<'EOF'
$b64
EOF
chmod +x /tmp/collect-itpp130b.sh
/tmp/collect-itpp130b.sh"

pscp -pw $SshCredential -batch @hostKeyArgs "${remote}:/tmp/itpp130b-capture/*" $OutDir
