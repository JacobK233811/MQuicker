cd $HOME/MQuicker

url='https://raw.githubusercontent.com/JacobK233811/MQuicker/main/checker.py'
rm -f checker.py
Dest=$HOME/MQuicker/checker.py
curl -fsSL $url -o $Dest || exit 1
echo "Downloaded checker.py from main"

url='https://raw.githubusercontent.com/JacobK233811/MQuicker/main/source_finder.py'
rm -f source_finder.py
Dest=$HOME/MQuicker/source_finder.py
curl -fsSL $url -o $Dest || exit 1
echo "Downloaded source_finder.py from main"
