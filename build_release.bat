@echo off
title Build ExamReady Junior WAEC release
cd /d "%~dp0"
echo Getting the latest code from GitHub...
git pull
cd flutter_examready
echo Getting packages...
call flutter pub get
echo Building the app file. This can take several minutes...
call flutter build appbundle --release
if errorlevel 1 (
  echo.
  echo BUILD FAILED. Copy the red error above and send it to Claude.
  pause
  exit /b 1
)
copy /Y "build\app\outputs\bundle\release\app-release.aab" "%USERPROFILE%\Downloads\ExamReady-Junior-WAEC-1.0.1.aab"
echo.
echo DONE. The file is in your Downloads folder:
echo ExamReady-Junior-WAEC-1.0.1.aab
explorer /select,"%USERPROFILE%\Downloads\ExamReady-Junior-WAEC-1.0.1.aab"
pause
