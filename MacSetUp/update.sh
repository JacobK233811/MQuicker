cd $HOME/MQuicker
url='https://raw.githubusercontent.com/JacobK233811/MQuicker/main/checker.py'
rm checker.py
Dest=$HOME/MQuicker/checker.py

curl $url -L -o $Dest
