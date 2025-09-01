@echo off
echo YouTube Downloader Setup Script for Windows
echo ==========================================

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python from https://python.org
    pause
    exit /b 1
)

echo Running Python setup script...
python setup.py

if errorlevel 1 (
    echo Setup failed!
    pause
    exit /b 1
)

echo.
echo Setup completed! You can now run:
echo   venv\Scripts\activate
echo   python youtube_downloader.py
echo.
pause