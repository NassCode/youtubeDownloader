@echo off
echo Installing FFmpeg for merging video and audio...

echo.
echo Downloading FFmpeg...
curl -L "https://github.com/BtbN/FFmpeg-Builds/releases/download/latest/ffmpeg-master-latest-win64-gpl.zip" -o ffmpeg.zip

echo.
echo Extracting FFmpeg...
powershell -command "Expand-Archive -Path 'ffmpeg.zip' -DestinationPath '.' -Force"

echo.
echo Moving FFmpeg to venv...
for /d %%i in (ffmpeg-master-*) do (
    move "%%i\bin\ffmpeg.exe" "venv\Scripts\"
    move "%%i\bin\ffprobe.exe" "venv\Scripts\"
)

echo.
echo Cleaning up...
del ffmpeg.zip
for /d %%i in (ffmpeg-master-*) do rmdir /s /q "%%i"

echo.
echo FFmpeg installed successfully!
echo You can now download merged videos.

pause