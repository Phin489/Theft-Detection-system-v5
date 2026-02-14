@echo off
REM Push The Eye to GitHub (Phin489)
REM 1) Create repo at https://github.com/new named TheEye (Public, no README)
REM 2) Then run this script

cd /d "c:\Users\user 2\Desktop\THE EYE"

echo Checking for Git...
git --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Git is not installed or not in PATH.
    echo Download Git from: https://git-scm.com/download/win
    echo After installing, restart and run this script again.
    pause
    exit /b 1
)

if not exist .git (
    echo Initializing Git repository...
    git init
    git branch -M main
)

echo Adding all files...
git add .

echo Committing...
git commit -m "Phase 1: The Eye - Theft detection YOLOv11 Streamlit WhatsApp"
if errorlevel 1 (
    echo No changes to commit, or commit failed. Continuing...
)

echo.
echo Adding remote origin for Phin489/TheEye...
git remote remove origin 2>nul
git remote add origin https://github.com/Phin489/TheEye.git

echo.
echo Pushing to GitHub...
echo If prompted: use your GitHub username and a Personal Access Token as password.
git push -u origin main

echo.
echo If push succeeded: https://github.com/Phin489/TheEye
echo Then deploy at: https://share.streamlit.io
pause
