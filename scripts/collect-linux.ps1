param(
    [string]$HostName = "192.168.68.82",
    [string]$User = "ben",
    [string]$OutDir = "captures/linux",
    [string]$Password = $env:ITPP130B_SSH_PASSWORD,
    [string]$HostKey = "ssh-ed25519 255 SHA256:KY3ABZ92TVK+G9SV7pmmCNB6jC07omPiACfS6uUBzDQ"
)

if (-not $Password) {
    $secure = Read-Host "SSH password for $User@$HostName" -AsSecureString
    $Password = [Runtime.InteropServices.Marshal]::PtrToStringAuto(
        [Runtime.InteropServices.Marshal]::SecureStringToBSTR($secure)
    )
}

New-Item -ItemType Directory -Force $OutDir | Out-Null

$remote = "$User@$HostName"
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

run 00-system.txt hostnamectl
run 01-uname.txt uname -a
run 10-lsusb.txt lsusb
run 11-lsusb-tree.txt lsusb -t
run 12-lsusb-verbose.txt lsusb -v
run 13-usb-devices.txt usb-devices
run 14-sysfs-printer.txt sh -c 'for d in /sys/bus/usb/devices/*; do [ -f "$d/idVendor" ] || continue; if [ "$(cat "$d/idVendor")" = "5958" ] && [ "$(cat "$d/idProduct")" = "0130" ]; then echo "### $d"; for f in busnum devnum devpath idVendor idProduct bcdDevice bDeviceClass bDeviceSubClass bDeviceProtocol manufacturer product serial speed bNumConfigurations authorized configuration; do [ -r "$d/$f" ] && printf "%s=" "$f" && cat "$d/$f"; done; find "$d" -maxdepth 2 -type f \( -name bInterfaceClass -o -name bInterfaceSubClass -o -name bInterfaceProtocol -o -name bInterfaceNumber -o -name interface -o -name modalias \) -print -exec cat {} \;; fi; done'
run 20-dmesg-usb.txt sh -c 'printf password | sudo -S -p "" dmesg | grep -iE "usb|printer|lp|usblp|munbyn|label|thermal|5958|0130|ITPP" | tail -300'
run 21-devnodes-before.txt sh -c 'ls -l /dev/usb /dev/lp* 2>/dev/null || true; lsmod | grep -E "usblp|usbcore|lp" || true'
run 22-modprobe-usblp.txt sh -c 'printf password | sudo -S -p "" modprobe usblp'
run 23-devnodes-after.txt sh -c 'ls -l /dev/usb /dev/lp* 2>/dev/null || true; lsmod | grep -E "usblp|usbcore|lp" || true'
run 30-cups-status.txt sh -c 'lpstat -v -p -d 2>&1 || true; (command -v lpinfo >/dev/null && lpinfo -v 2>&1) || true; systemctl status cups --no-pager 2>&1 || true'
run 40-packages.txt sh -c 'dpkg -l | grep -Ei "cups|printer|foo2|zj|gutenprint|raster|escpos|libusb|usbutils|python3-usb" || true'
printf '%s\n' "$out"
'@

$script = $script.Replace("printf password | sudo", "printf '$Password' | sudo")
$b64 = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes($script))

plink -ssh $remote -pw $Password -batch -hostkey $HostKey "base64 -d >/tmp/collect-itpp130b.sh <<'EOF'
$b64
EOF
chmod +x /tmp/collect-itpp130b.sh
/tmp/collect-itpp130b.sh"

pscp -pw $Password -batch -hostkey $HostKey "${remote}:/tmp/itpp130b-capture/*" $OutDir
