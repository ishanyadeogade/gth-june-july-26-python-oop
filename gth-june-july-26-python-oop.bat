@echo off
setlocal EnableExtensions
title GitHub Project Uploader

REM ============================================================
REM CONFIGURATION - EDIT THESE VALUES FOR ANOTHER PROJECT
REM ============================================================

set "OWNER=ishanyadeogade"
set "BASE=D:\Workspace\workspace-python"
set "REPO=gth-june-july-26-python-oop"
set "PROJECT=%BASE%\%REPO%"
set "REMOTE=https://github.com/%OWNER%/%REPO%.git"
set "COMMIT_MESSAGE=python oop practice"
set "GIT_NAME=Ishanya Deogade"
set "GIT_EMAIL=ishanyadeogade@users.noreply.github.com"

echo.
echo ============================================================
echo                 GITHUB PROJECT UPLOADER
echo ============================================================
echo.
echo Project : %PROJECT%
echo GitHub  : https://github.com/%OWNER%/%REPO%
echo.

REM ============================================================
REM CHECK PROJECT FOLDER
REM ============================================================

if not exist "%PROJECT%\" (
    echo ERROR: Project folder does not exist:
    echo %PROJECT%
    echo.
    echo Check BASE and REPO in the CONFIGURATION section.
    goto :FAIL
)

REM ============================================================
REM CHECK / INSTALL WINGET
REM ============================================================

where winget >nul 2>&1
if errorlevel 1 (
    echo ERROR: Windows Package Manager ^(winget^) was not found.
    echo.
    echo Install or update "App Installer" from Microsoft Store,
    echo then run this file again.
    echo You can also install Git and GitHub CLI manually:
    echo   Git: https://git-scm.com/download/win
    echo   GitHub CLI: https://cli.github.com/
    goto :FAIL
)

REM ============================================================
REM CHECK / INSTALL GIT
REM ============================================================

where git >nul 2>&1
if errorlevel 1 (
    echo Git was not found. Installing Git for Windows...
    winget install --id Git.Git -e --source winget --accept-package-agreements --accept-source-agreements
    if errorlevel 1 (
        echo ERROR: Git installation failed.
        goto :FAIL
    )
)

REM Refresh PATH for the current batch session after installation.
if exist "%ProgramFiles%\Git\cmd\git.exe" set "PATH=%ProgramFiles%\Git\cmd;%PATH%"
if exist "%ProgramFiles%\Git\bin\git.exe" set "PATH=%ProgramFiles%\Git\bin;%PATH%"
if exist "%LocalAppData%\Programs\Git\cmd\git.exe" set "PATH=%LocalAppData%\Programs\Git\cmd;%PATH%"

where git >nul 2>&1
if errorlevel 1 (
    echo ERROR: Git is installed but could not be found in PATH.
    echo Close this window, open a new CMD window, and run this file again.
    goto :FAIL
)

echo.
echo Git version:
git --version
if errorlevel 1 goto :FAIL

REM ============================================================
REM CHECK / INSTALL GITHUB CLI
REM ============================================================

where gh >nul 2>&1
if errorlevel 1 (
    echo.
    echo GitHub CLI was not found. Installing GitHub CLI...
    winget install --id GitHub.cli -e --source winget --accept-package-agreements --accept-source-agreements
    if errorlevel 1 (
        echo ERROR: GitHub CLI installation failed.
        goto :FAIL
    )
)

REM Refresh PATH for the current batch session after installation.
if exist "%ProgramFiles%\GitHub CLI\gh.exe" set "PATH=%ProgramFiles%\GitHub CLI;%PATH%"
if exist "%LocalAppData%\Programs\GitHub CLI\gh.exe" set "PATH=%LocalAppData%\Programs\GitHub CLI;%PATH%"

where gh >nul 2>&1
if errorlevel 1 (
    echo ERROR: GitHub CLI is installed but could not be found in PATH.
    echo Close this window, open a new CMD window, and run this file again.
    goto :FAIL
)

echo.
echo GitHub CLI version:
gh --version
if errorlevel 1 goto :FAIL

REM ============================================================
REM GITHUB AUTHENTICATION
REM ============================================================

echo.
echo Checking GitHub authentication...
gh auth status >nul 2>&1

if errorlevel 1 (
    echo.
    echo You are not logged in to GitHub.
    echo A browser authentication window will be opened.
    echo Follow the instructions in the browser and return here.
    echo.
    gh auth login --hostname github.com --git-protocol https --web
    if errorlevel 1 (
        echo ERROR: GitHub browser authentication failed or was cancelled.
        goto :FAIL
    )
)

gh auth status
if errorlevel 1 (
    echo ERROR: GitHub authentication could not be verified.
    goto :FAIL
)

REM ============================================================
REM TRUST THIS REPOSITORY FOR THE CURRENT WINDOWS USER
REM ============================================================

echo.
echo Configuring Git safe.directory...
git config --global --add safe.directory "%PROJECT%"
if errorlevel 1 (
    echo ERROR: Could not add this repository to safe.directory.
    goto :FAIL
)

REM ============================================================
REM INITIALIZE GIT IF REQUIRED
REM ============================================================

git -C "%PROJECT%" rev-parse --is-inside-work-tree >nul 2>&1
if errorlevel 1 (
    echo Git repository not initialized. Initializing...
    git -C "%PROJECT%" init
    if errorlevel 1 goto :FAIL
)

REM ============================================================
REM CONFIGURE GIT IDENTITY AND WINDOWS LINE ENDINGS
REM ============================================================

echo.
echo Configuring Git identity and line endings...

git -C "%PROJECT%" config user.name "%GIT_NAME%"
if errorlevel 1 goto :FAIL

git -C "%PROJECT%" config user.email "%GIT_EMAIL%"
if errorlevel 1 goto :FAIL

git config --global core.autocrlf true
if errorlevel 1 goto :FAIL

REM ============================================================
REM USE MAIN BRANCH
REM ============================================================

git -C "%PROJECT%" branch -M main
if errorlevel 1 goto :FAIL

REM ============================================================
REM STAGE CHANGES AND COMMIT ONLY WHEN NECESSARY
REM ============================================================

echo.
echo Checking project changes...

git -C "%PROJECT%" add -A
if errorlevel 1 goto :FAIL

git -C "%PROJECT%" diff --cached --quiet
if errorlevel 2 (
    echo ERROR: Could not inspect staged changes.
    goto :FAIL
)
if errorlevel 1 (
    echo Changes found. Creating commit...
    git -C "%PROJECT%" commit -m "%COMMIT_MESSAGE%"
    if errorlevel 1 goto :FAIL
) else (
    echo No new changes to commit.
)

REM Ensure the repository has at least one commit.
git -C "%PROJECT%" rev-parse --verify HEAD >nul 2>&1
if errorlevel 1 (
    echo ERROR: This project has no commit and no files to commit.
    echo Add at least one project file and run this script again.
    goto :FAIL
)

REM ============================================================
REM CHECK OR CREATE GITHUB REPOSITORY
REM ============================================================

echo.
echo Checking GitHub repository...

gh repo view "%OWNER%/%REPO%" >nul 2>&1
if errorlevel 1 (
    echo Repository was not found or is not accessible.
    echo Attempting to create it as a public repository...
    gh repo create "%OWNER%/%REPO%" --public
    if errorlevel 1 (
        echo ERROR: Could not create the GitHub repository.
        echo Check your internet connection, account, permissions,
        echo and whether a repository with this name already exists.
        goto :FAIL
    )
) else (
    echo GitHub repository already exists.
)

REM ============================================================
REM CONFIGURE OR UPDATE ORIGIN
REM ============================================================

echo.
echo Configuring origin remote...

git -C "%PROJECT%" remote get-url origin >nul 2>&1
if errorlevel 1 (
    git -C "%PROJECT%" remote add origin "%REMOTE%"
) else (
    git -C "%PROJECT%" remote set-url origin "%REMOTE%"
)
if errorlevel 1 goto :FAIL

REM ============================================================
REM PUSH TO GITHUB
REM ============================================================

echo.
echo Uploading project to GitHub...
git -C "%PROJECT%" push -u origin main
if errorlevel 1 (
    echo.
    echo ERROR: Push failed.
    echo Your local commit is preserved. Review the error above.
    echo If GitHub contains unrelated commits, they may need to
    echo be integrated before pushing. This script will not force-push.
    goto :FAIL
)

REM ============================================================
REM VERIFY FINAL STATUS
REM ============================================================

echo.
echo Verifying repository status...
git -C "%PROJECT%" status
if errorlevel 1 goto :FAIL

echo.
echo ============================================================
echo                  UPLOAD SUCCESSFUL!
echo ============================================================
echo.
echo Repository:
echo https://github.com/%OWNER%/%REPO%
echo.
echo Your project has been pushed to GitHub successfully.
echo.
pause
exit /b 0

REM ============================================================
REM ERROR HANDLER
REM ============================================================

:FAIL
echo.
echo ============================================================
echo                     OPERATION FAILED
echo ============================================================
echo.
echo No success message was reported.
echo Review the error above, correct it, and run this file again.
echo.
pause
exit /b 1
