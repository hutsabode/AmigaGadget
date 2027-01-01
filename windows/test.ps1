# Runs on GitHub's Windows machines: the test, and pictures of the screen
Add-Type -AssemblyName System.Windows.Forms, System.Drawing
function Picture($name) {
  $b = [System.Windows.Forms.SystemInformation]::VirtualScreen; $p = New-Object System.Drawing.Bitmap $b.Width, $b.Height
  [System.Drawing.Graphics]::FromImage($p).CopyFromScreen($b.Location, [System.Drawing.Point]::Empty, $b.Size); $p.Save("$PWD\$name.png")
  $m = New-Object System.IO.MemoryStream; $p.Save($m, [System.Drawing.Imaging.ImageFormat]::Jpeg); "PICTURE $name " + [Convert]::ToBase64String($m.ToArray())
}
Set-Location "$PSScriptRoot\..\dist"
# A window that GitHub leaves open on some of its machines
Stop-Process -Name SystemPropertiesPerformance -Force -ErrorAction SilentlyContinue
Get-CimInstance Win32_OperatingSystem | ForEach-Object { "$($_.Caption) $($_.BuildNumber)" }
"explorer: $((Get-Process explorer -ErrorAction SilentlyContinue).Count)"
# Version 1.0.1, when it was called Depth Gadget, runs already. The new one has to take its place
Invoke-WebRequest "https://raw.githubusercontent.com/hutsabode/AmigaGadget/88f011e6466868e1ae0bed31031139f374758780/download/depth-gadget-1.0.1-windows.zip" -OutFile old.zip; Expand-Archive old.zip old
Start-Process "old\Depth Gadget.exe" -ArgumentList /quiet; Start-Sleep 2
"the old one runs: $((Get-Process 'Depth Gadget' -ErrorAction SilentlyContinue).Count)"
& .\test.exe "$PWD\AmigaGadget.exe"; $bad = $LASTEXITCODE
Picture windows
Start-Process ".\AmigaGadget.exe"; Start-Sleep 2; Picture settings
$old = @(Get-Process 'Depth Gadget' -ErrorAction SilentlyContinue).Count; $new = @(Get-Process AmigaGadget -ErrorAction SilentlyContinue).Count
$run = Get-Item HKCU:\Software\Microsoft\Windows\CurrentVersion\Run
"after the update: $old old and $new new running; starts with Windows: $($run.GetValue('AmigaGadget')) / old entry: '$($run.GetValue('Depth Gadget'))'"
if ($old -ne 0 -or $new -ne 1 -or $run.GetValue('Depth Gadget') -or -not $run.GetValue('AmigaGadget')) { "BAD  the update"; $bad++ }
exit $bad
