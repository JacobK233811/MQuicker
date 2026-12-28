# MQuicker one-step installer for Windows. No Miniconda needed.
$ErrorActionPreference = "Stop"
$InstallDir = "C:\MQuicker"
$ArchiveUrl = "https://github.com/JacobK233811/MQuicker/archive/refs/heads/main.zip"

$py = Get-Command py -ErrorAction SilentlyContinue
$python = Get-Command python -ErrorAction SilentlyContinue
if (-not $py -and -not $python) {
    Write-Host "Python 3 is required. Install it from https://www.python.org/downloads/ and run this script again."
    exit 1
}

if (-not (Test-Path $InstallDir)) {
    Write-Host "Downloading MQuicker to $InstallDir ..."
    $zip = Join-Path $env:TEMP "MQuicker.zip"
    $extract = Join-Path $env:TEMP "MQuicker-extract"
    if (Test-Path $extract) { Remove-Item -Recurse -Force $extract }
    Invoke-WebRequest -Uri $ArchiveUrl -OutFile $zip
    Expand-Archive -Path $zip -DestinationPath $extract -Force
    Move-Item (Join-Path $extract "MQuicker-main") $InstallDir
}

Set-Location $InstallDir
Write-Host "Creating the Python environment..."
if ($py) { & py -3 -m venv .venv } else { & python -m venv .venv }
& ".\.venv\Scripts\python.exe" -m pip install --upgrade pip
& ".\.venv\Scripts\python.exe" -m pip install -r requirements.txt
try {
    & ".\.venv\Scripts\python.exe" -m pip install -r requirements-optional.txt
} catch {
    Write-Warning "Optional packages failed to install. Dynamic sources will be unavailable."
}

Write-Host "MQuicker is ready. Start it with: powershell -ExecutionPolicy Bypass -File C:\MQuicker\WindowsSetUp\launch.ps1"
& ".\.venv\Scripts\python.exe" checker.py
