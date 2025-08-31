@echo off
setlocal enabledelayedexpansion

echo 🎬 YouTube Video Downloader
echo ==========================

:: Choose download method
echo.
echo 🔧 Choose download method:
echo 1) pytube (original)
echo 2) yt-dlp (more reliable)

set /p "method=Choose method (1-2, default: 2): "

if "%method%"=="" set "method=2"

if "%method%"=="1" (
    set "script=app.py"
    echo Using pytube...
) else if "%method%"=="2" (
    set "script=app_ytdlp.py"
    echo Using yt-dlp...
) else (
    echo ❌ Invalid option. Using yt-dlp.
    set "script=app_ytdlp.py"
)

:: Get YouTube URL
set /p "url=🔗 Enter YouTube video URL: "

if "%url%"=="" (
    echo ❌ No URL provided!
    pause
    exit /b 1
)

:: Get quality preference
echo.
echo 📋 Quality Options:
echo 1) Interactive mode (show all available qualities)
echo 2) Best quality
echo 3) Worst quality
echo 4) Specify resolution (e.g., 720p, 1080p)

set /p "quality_option=🎯 Choose option (1-4): "

if "%quality_option%"=="1" (
    set "quality="
) else if "%quality_option%"=="2" (
    set "quality=best"
) else if "%quality_option%"=="3" (
    set "quality=worst"
) else if "%quality_option%"=="4" (
    set /p "quality=📺 Enter resolution (e.g., 720p, 1080p): "
) else (
    echo ❌ Invalid option. Using interactive mode.
    set "quality="
)

:: Get output directory
set /p "output_dir=📁 Enter output directory (default: downloads): "

if "%output_dir%"=="" (
    set "output_dir=downloads"
)

echo.
echo 🚀 Starting download...
echo URL: %url%
if "%quality%"=="" (
    echo Quality: Interactive mode
) else (
    echo Quality: %quality%
)
echo Output: %output_dir%
echo.

:: Check if virtual environment exists
if not exist "venv" (
    echo ❌ Virtual environment not found! Please run: python -m venv venv
    pause
    exit /b 1
)

echo 🔧 Activating virtual environment...

:: Build and execute command
set "cmd=venv\Scripts\python !script!"

if not "%quality%"=="" (
    set "cmd=!cmd! -q "%quality%""
)

if not "%output_dir%"=="" (
    set "cmd=!cmd! -o "%output_dir%""
)

set "cmd=!cmd! "%url%""

:: Execute the command
call !cmd!

echo.
echo ✅ Script completed!
pause