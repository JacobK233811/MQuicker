# Update MQuicker code. Your saved reading list stays in place.
$ErrorActionPreference = "Stop"
$InstallDir = "C:\\MQuicker"
$ExpectedBranch = "main"
$ArchiveUrl = "https://github.com/JacobK233811/MQuicker/archive/refs/heads/main.zip"
Set-Location $InstallDir

if (Test-Path ".git") {
    try {
        $branch = git branch --show-current 2>$null
    } catch {
        Write-Host "Cannot read the git branch. Is Git installed?"
        exit 1
    }
    if ($LASTEXITCODE -ne 0 -or -not $branch) {
        Write-Host "Cannot read the git branch. Is Git installed?"
        exit 1
    }
    $branch = $branch.Trim()
    if ($branch -ne $ExpectedBranch) {
        Write-Host "Wrong branch: found '$branch'. Expected '$ExpectedBranch'."
        Write-Host "Switch to $ExpectedBranch and run update.ps1 again."
        exit 1
    }
    Write-Host "Updating with git..."
    git pull --ff-only
    if ($LASTEXITCODE -ne 0) {
        Write-Host "Git pull failed. Update stopped."
        exit 1
    }
} else {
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
    $launchDir = Join-Path $InstallDir "WindowsSetUp"
    if (-not (Test-Path $launchDir)) { New-Item -ItemType Directory -Path $launchDir -Force | Out-Null }
    Copy-Item -Force (Join-Path $extract "MQuicker-main\WindowsSetUp\launch.ps1") (Join-Path $launchDir "launch.ps1")
    Remove-Item -Recurse -Force $extract, $zip
}

$Python = Join-Path $InstallDir ".venv\Scripts\python.exe"
if (-not (Test-Path $Python)) {
    Write-Host "Missing .venv: $InstallDir\.venv"
    Write-Host "Make it with: py -3 -m venv $InstallDir\.venv"
    Write-Host "Then run update.ps1 again."
    exit 1
}
Write-Host "Installing packages..."
& $Python -m pip install -r (Join-Path $InstallDir "requirements.txt")
if ($LASTEXITCODE -ne 0) {
    Write-Host "Package install failed: requirements.txt"
    exit 1
}
& $Python -m pip install -r (Join-Path $InstallDir "requirements-optional.txt")
if ($LASTEXITCODE -ne 0) {
    Write-Host "Package install failed: requirements-optional.txt"
    exit 1
}
Write-Host "Updated. Run WindowsSetUp\launch.ps1 to start MQuicker."
