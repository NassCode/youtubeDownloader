@echo off
setlocal enabledelayedexpansion

echo YouTube Video Downloader
echo ========================

:: Get YouTube URL
set /p "url=Enter YouTube video URL: "

if "%url%"=="" (
    echo No URL provided!
    pause
    exit /b 1
)

:: Get quality preference
echo.
echo Quality Options:
echo 1) Best quality (highest available)
echo 2) 1080p
echo 3) 720p
echo 4) 480p

set /p "quality_option=Choose quality (1-4): "

if "%quality_option%"=="1" (
    set "quality=best"
) else if "%quality_option%"=="2" (
    set "quality=1080p"
) else if "%quality_option%"=="3" (
    set "quality=720p"
) else if "%quality_option%"=="4" (
    set "quality=480p"
) else (
    echo Invalid option. Using best quality.
    set "quality=best"
)

:: Get output directory
set /p "output_dir=Enter output directory (default: downloads): "

if "%output_dir%"=="" (
    set "output_dir=downloads"
)

echo.
echo Starting download...
echo URL: %url%
echo Quality: %quality%
echo Output: %output_dir%
echo.

:: Check if virtual environment exists
if not exist "venv" (
    echo Virtual environment not found! Please run: python -m venv venv
    pause
    exit /b 1
)

:: Execute the download
set "cmd=venv\Scripts\python youtube_downloader.py -q "%quality%" -o "%output_dir%" "%url%""

call !cmd!

echo.
echo Script completed!
pause