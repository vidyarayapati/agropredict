@echo off
setlocal EnableExtensions
cd /d "%~dp0"
title AgroPredict Launcher

echo.
echo  Starting AgroPredict (one window - do not close until you are done)...
echo.

python run_all.py
if errorlevel 1 (
    echo.
    echo Failed. Read messages above and check the logs folder: logs\
    pause
    exit /b 1
)

pause
