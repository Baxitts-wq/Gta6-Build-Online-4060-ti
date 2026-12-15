@echo off
rem Starts the sixm server with server.toml's settings. Close the window (or Ctrl+C) to stop it.
rem `restart` in its console ends it with code 75, and it starts again here.
cd /d "%~dp0"
set SIXM_RESTART=exit
:start
sixm-server.exe %*
if errorlevel 75 if not errorlevel 76 goto start
pause
