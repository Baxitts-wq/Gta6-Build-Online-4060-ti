@echo off
rem Heberge une partie SixM : les autres joueurs te rejoignent avec F8 dans le jeu.
cd /d "%~dp0sixm-server\sixm-server-p11"
echo Ton IP locale :
ipconfig | findstr /i "IPv4"
call start.bat
