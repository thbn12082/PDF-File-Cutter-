$appFolder = Split-Path -Parent $MyInvocation.MyCommand.Path
$targetPath = Join-Path $appFolder "dist\PDF_Cutter.exe"
$iconPath = Join-Path $appFolder "app.ico"
$shortcutPath = Join-Path ([Environment]::GetFolderPath("Desktop")) "PDF Cutter.lnk"

if (-not (Test-Path $targetPath)) {
    Write-Error "Executable not found: $targetPath"
    exit 1
}

$WshShell = New-Object -ComObject WScript.Shell
$Shortcut = $WshShell.CreateShortcut($shortcutPath)
$Shortcut.TargetPath = $targetPath
$Shortcut.WorkingDirectory = Split-Path -Parent $targetPath
$Shortcut.Description = "PDF Cutter Pro"
$Shortcut.WindowStyle = 1

if (Test-Path $iconPath) {
    $Shortcut.IconLocation = $iconPath
}

$Shortcut.Save()

Write-Host "Desktop shortcut created: $shortcutPath"
