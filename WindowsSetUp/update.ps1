cd c:\MQuicker
$url = 'https://raw.githubusercontent.com/JacobK233811/MQuicker/main/checker.py'
rm checker.py
$Dest = 'C:\MQuicker\checker.py'
$web = New-Object -TypeName System.Net.WebClient
$web.DownloadFile($url, $Dest)
