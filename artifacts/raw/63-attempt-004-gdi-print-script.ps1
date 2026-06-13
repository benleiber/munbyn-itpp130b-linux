param([string]$PrinterName)
Add-Type -AssemblyName System.Drawing
Add-Type -AssemblyName System.Windows.Forms
$doc = New-Object System.Drawing.Printing.PrintDocument
$doc.PrinterSettings.PrinterName = $PrinterName
$doc.DocumentName = 'ATTEMPT-004 GDI TEST'
$paper = New-Object System.Drawing.Printing.PaperSize('4x6 Label', 400, 600)
$doc.DefaultPageSettings.PaperSize = $paper
$doc.DefaultPageSettings.Margins = New-Object System.Drawing.Printing.Margins(0, 0, 0, 0)
$doc.OriginAtMargins = $false
$doc.add_PrintPage({
    param($sender, $e)
    $g = $e.Graphics
    $g.PageUnit = [System.Drawing.GraphicsUnit]::Display
    $black = [System.Drawing.Brushes]::Black
    $pen = New-Object System.Drawing.Pen([System.Drawing.Color]::Black, 6)
    $thin = New-Object System.Drawing.Pen([System.Drawing.Color]::Black, 2)
    $fontBig = New-Object System.Drawing.Font('Arial', 42, [System.Drawing.FontStyle]::Bold)
    $fontMid = New-Object System.Drawing.Font('Arial', 20, [System.Drawing.FontStyle]::Bold)
    $fontSmall = New-Object System.Drawing.Font('Arial', 11, [System.Drawing.FontStyle]::Regular)
    $g.DrawRectangle($pen, 8, 8, 384, 584)
    $g.DrawRectangle($thin, 24, 24, 352, 552)
    $g.DrawString('ATTEMPT', $fontBig, $black, 52, 92)
    $g.DrawString('004', $fontBig, $black, 132, 165)
    $g.DrawString('GDI DRIVER TEST', $fontMid, $black, 76, 255)
    $g.DrawString('If visible, official Windows driver path works.', $fontSmall, $black, 42, 345)
    $g.DrawString('4 x 6 dimension/border check', $fontSmall, $black, 88, 370)
    for ($x = 50; $x -le 350; $x += 50) {
        $g.DrawLine($thin, $x, 8, $x, 34)
        $g.DrawLine($thin, $x, 566, $x, 592)
    }
    for ($y = 50; $y -le 550; $y += 50) {
        $g.DrawLine($thin, 8, $y, 34, $y)
        $g.DrawLine($thin, 366, $y, 392, $y)
    }
    $e.HasMorePages = $false
})
$doc.Print()
