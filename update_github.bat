@echo off
REM Script to update GitHub with new learning projects
REM Usage: update_github.bat "commit message"

echo ========================================
echo Agentic AI Learning - GitHub Update
echo ========================================
echo.

REM Check if commit message is provided
if "%~1"=="" (
    echo Usage: update_github.bat "your commit message"
    echo Example: update_github.bat "Added Day 5 projects"
    exit /b 1
)

echo Adding all changes to git...
git add .

echo Committing changes: %~1
git commit -m "%~1"

echo Pushing to GitHub...
git push

echo.
echo ========================================
echo GitHub update completed successfully!
echo ========================================
