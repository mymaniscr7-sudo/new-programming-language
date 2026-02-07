@echo off
REM Associate .ez files with Eazy
REM Run as Administrator

echo ========================================
echo Eazy File Association Setup
echo ========================================
echo.
echo This will associate .ez files with Eazy
echo Run this as Administrator!
echo.
pause

REM Get eazy.exe path
set EAZY_EXE=%cd%\dist\eazy.exe

if not exist "%EAZY_EXE%" (
    echo Error: eazy.exe not found at %EAZY_EXE%
    pause
    exit /b 1
)

REM Create file association
assoc .ez=EazyFile
ftype EazyFile="%EAZY_EXE%" run "%%1"

echo.
echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo You can now double-click .ez files to run them!
echo Or right-click and "Open with" to choose Eazy
echo.
pause
