@echo off
cd /d "%~dp0"
echo CCNA Quiz starting at http://localhost:8080
echo ブラウザで開いてください。終了は Ctrl+C
python -m http.server 8080
