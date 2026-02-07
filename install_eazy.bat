@echo off
REM Eazy Language Installer for Windows
REM This adds eazy.exe to your PATH

echo ========================================
echo Eazy Language Installer
echo ========================================
echo.

REM Check if dist\eazy.exe exists
if not exist "dist\eazy.exe" (
    echo Error: eazy.exe not found!
    echo Please run: python build_standalone.py
    pause
    exit /b 1
)

REM Get current directory
set EAZY_DIR=%cd%\dist

echo Installing Eazy to: %EAZY_DIR%
echo.

REM Add to PATH (user environment variable)
setx PATH "%PATH%;%EAZY_DIR%"

echo.
echo ========================================
echo Installation Complete!
echo ========================================
echo.
echo Restart your terminal and try:
echo   eazy run program.ez
echo   eazy build program.ez -t python
echo.
echo To associate .ez files with Eazy:
echo   Run: setup_file_association.bat
echo.
pause
