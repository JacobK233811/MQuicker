# Update MQuicker code. Your saved reading list stays in place.
$ErrorActionPreference = "Stop"
$InstallDir = "C:\MQuicker"
$ArchiveUrl = "https://github.com/JacobK233811/MQuicker/archive/refs/heads/main.zip"
Set-Location $InstallDir

if (Test-Path ".git") {
    Write-Host "Updating with git..."
    git pull --ff-only
    exit 0
}

Write-Host "Downloading the latest code..."
$zip = Join-Path $env:TEMP "MQuicker-update.zip"
$extract = Join-Path $env:TEMP "MQuicker-update"
if (Test-Path $extract) { Remove-Item -Recurse -Force $extract }
Invoke-WebRequest -Uri $ArchiveUrl -OutFile $zip
Expand-Archive -Path $zip -DestinationPath $extract -Force
foreach ($item in "checker.py", "mquicker", "requirements.txt", "requirements-optional.txt") {
    $source = Join-Path $extract "MQuicker-main\$item"
    $target = Join-Path $InstallDir $item
    if (Test-Path $target) { Remove-Item -Recurse -Force $target }
    Copy-Item -Recurse -Force $source $target
}
Remove-Item -Recurse -Force $extract, $zip
Write-Host "Updated. Run WindowsSetUp\launch.ps1 to start MQuicker."
