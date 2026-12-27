cd c:\MQuicker
$web = New-Object -TypeName System.Net.WebClient
$url = 'https://raw.githubusercontent.com/JacobK233811/MQuicker/main/checker.py'
Remove-Item checker.py -ErrorAction SilentlyContinue
$Dest = 'C:\MQuicker\checker.py'
$web.DownloadFile($url, $Dest)
Write-Host "Downloaded checker.py from main"
$url = 'https://raw.githubusercontent.com/JacobK233811/MQuicker/main/source_finder.py'
Remove-Item source_finder.py -ErrorAction SilentlyContinue
$Dest = 'C:\MQuicker\source_finder.py'
$web.DownloadFile($url, $Dest)
Write-Host "Downloaded source_finder.py from main"
