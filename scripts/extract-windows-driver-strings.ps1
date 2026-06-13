param(
    [string]$DriverDir = "drivers",
    [string]$OutFile = "artifacts/raw/driver-string-search.txt"
)

$terms = @(
    "TSPL", "TSC", "ZPL", "EPL", "CPCL", "ESC/POS", "Beeprt",
    "Raster", "Label", "Thermal", "BITMAP", "DENSITY", "SPEED",
    "SIZE", "GAP", "CLS", "TEXT", "BARCODE", "USBPRINT", "ITPP130",
    "Munbyn", "MUNBYN"
)

New-Item -ItemType Directory -Force (Split-Path $OutFile) | Out-Null
"" | Out-File -Encoding utf8 $OutFile

foreach ($file in Get-ChildItem $DriverDir -Recurse -File) {
    $bytes = [IO.File]::ReadAllBytes($file.FullName)
    $ascii = [Text.Encoding]::ASCII.GetString($bytes)
    $utf16 = [Text.Encoding]::Unicode.GetString($bytes)
    "### $($file.FullName)" | Out-File -Append -Encoding utf8 $OutFile
    foreach ($term in $terms) {
        if ($ascii -match [regex]::Escape($term) -or $utf16 -match [regex]::Escape($term)) {
            "FOUND $term" | Out-File -Append -Encoding utf8 $OutFile
        }
    }
    "" | Out-File -Append -Encoding utf8 $OutFile
}
