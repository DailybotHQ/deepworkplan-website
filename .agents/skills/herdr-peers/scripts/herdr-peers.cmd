@echo off
rem herdr-peers for PowerShell and cmd.exe; Git Bash uses the script next to it.
setlocal
set "HP_PY=python"
where py >nul 2>nul && set "HP_PY=py -3"
if defined HERDR_PEERS_PYTHON set "HP_PY=%HERDR_PEERS_PYTHON%"
%HP_PY% -B "%~dp0herdr_peers.py" %*
exit /b %ERRORLEVEL%
