
@echo off
setlocal EnableExtensions

title Python OOP GitHub Upload

set "BASE=D:\Workspace\workspace-python"
set "REPO=gth-june-july-26-python-oop"
set "REMOTE=https://github.com/ishanyadeogade/gth-june-july-26-python-oop.git"

echo.
echo ==========================================
echo       PYTHON GITHUB UPLOAD
echo ==========================================
echo.

REM Find project folder
set "PROJECT=%BASE%\%REPO%"

if not exist "%PROJECT%\" (
    echo ERROR: Project folder not found!
    echo Expected: %PROJECT%
    echo.
    echo Available folders:
    dir "%BASE%" /b /ad
    pause
    exit /b 1
)

REM Move into project folder
cd /d "%PROJECT%"

REM Initialize Git if needed
if not exist ".git\" (
    echo Initializing Git...
    git init
    if errorlevel 1 goto :ERROR
)

REM Configure Git identity
git config user.name "Ishanya Deogade"
git config user.email "ishanyadeogade@users.noreply.github.com"

REM Stage files
echo.
echo Adding files...
git add .
if errorlevel 1 goto :ERROR

REM Commit only if there are staged changes
git diff --cached --quiet

if errorlevel 1 (
    echo.
    echo Creating commit...
    git commit -m "python oop practice"
    if errorlevel 1 goto :ERROR
) else (
    echo No new changes to commit.
)

REM Set main branch
git branch -M main
if errorlevel 1 goto :ERROR

REM Check GitHub repository
echo.
echo Checking GitHub repository...

gh repo view "ishanyadeogade/%REPO%" >nul 2>&1

if errorlevel 1 (
    echo Repository not found. Creating repository...
    gh repo create "%REPO%" --public
    if errorlevel 1 goto :ERROR
) else (
    echo GitHub repository already exists.
)

REM Configure remote
echo.
echo Configuring remote...

git remote get-url origin >nul 2>&1

if errorlevel 1 (
    git remote add origin "%REMOTE%"
) else (
    git remote set-url origin "%REMOTE%"
)

if errorlevel 1 goto :ERROR

REM Push to GitHub
echo.
echo Uploading project to GitHub...

git push -u origin main
if errorlevel 1 goto :ERROR

echo.
echo ==========================================
echo       UPLOAD SUCCESSFUL!
echo ==========================================
echo.
echo Repository:
echo https://github.com/ishanyadeogade/%REPO%
echo.

pause
exit /b 0

:ERROR
echo.
echo ==========================================
echo       UPLOAD FAILED!
echo ==========================================
echo Please check the error messages above.
echo.
pause
exit /b 1
