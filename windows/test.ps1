# Runs on GitHub's Windows machines: the test, and pictures of the screen
Add-Type -AssemblyName System.Windows.Forms, System.Drawing
function Picture($name) {
  $b = [System.Windows.Forms.SystemInformation]::VirtualScreen; $p = New-Object System.Drawing.Bitmap $b.Width, $b.Height
  [System.Drawing.Graphics]::FromImage($p).CopyFromScreen($b.Location, [System.Drawing.Point]::Empty, $b.Size); $p.Save("$PWD\$name.png")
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
# The size that was applied is still there after the program was ended and started again
$size = { Add-Type -Name N -Namespace T -MemberDefinition '[DllImport("user32.dll",CharSet=CharSet.Unicode)] public static extern IntPtr FindWindow(string c,string t); [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr w,int[] r);' -ErrorAction SilentlyContinue
  $r = New-Object int[] 4; [void][T.N]::GetWindowRect([T.N]::FindWindow("DepthGadgetButton", "Front and back (corner)"), $r); $r[3] - $r[1] }
$was = & $size; Stop-Process -Name AmigaGadget; Start-Sleep 1; Start-Process ".\AmigaGadget.exe" -ArgumentList /quiet; Start-Sleep 2; $is = & $size
"after a restart: corner button $is high, before $was"; if ($is -ne $was -or $is -lt 55) { "BAD  the size after a restart"; $bad++ }
exit $bad
