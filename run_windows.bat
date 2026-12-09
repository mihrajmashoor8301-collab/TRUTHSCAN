@echo off
REM TRUTHSCAN Windows Launcher Script
REM Double-click this file to start TRUTHSCAN
REM Version: 1.1.0

setlocal enabledelayedexpansion

echo ========================================
echo    TRUTHSCAN - Digital Forensics
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH.
    echo.
    echo Please install Python from:
    echo   https://www.python.org/downloads/
    echo.
    echo Important: Check "Add Python to PATH" during installation.
    echo.
    pause
    exit /b 1
)

REM Show Python version
echo [1/4] Checking Python...
for /f "tokens=2" %%i in ('python --version 2^>^&1') do set PYTHON_VERSION=%%i
echo       Python %PYTHON_VERSION% found
echo.

REM Check if ffmpeg is installed
echo [2/4] Checking ffmpeg...
ffmpeg -version >nul 2>&1
if errorlevel 1 (
    echo WARNING: ffmpeg is not installed.
    echo.
    echo ffmpeg is required for MP3, OGG, FLAC, and other audio formats.
    echo WAV files will work without it.
    echo.
    echo To install ffmpeg:
    echo   winget install ffmpeg
    echo   or
    echo   choco install ffmpeg
    echo   or download from: https://ffmpeg.org/download.html
    echo.
    set INSTALL_FFMPEG=1
) else (
    echo       ffmpeg found
    set INSTALL_FFMPEG=0
)
echo.

REM Check if virtual environment exists
echo [3/4] Setting up virtual environment...
if not exist "venv" (
    echo       Creating virtual environment...
    python -m venv venv
    if errorlevel 1 (
        echo ERROR: Failed to create virtual environment.
        echo.
        echo Try running this script as Administrator.
        pause
        exit /b 1
    )
    echo       Virtual environment created
) else (
    echo       Virtual environment exists
)
echo.

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Check if dependencies are installed
echo [4/4] Checking dependencies...
python -c "import streamlit" >nul 2>&1
if errorlevel 1 (
    echo       Installing dependencies (this may take a minute)...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo ERROR: Failed to install dependencies.
        echo.
        echo Try running: pip install --upgrade pip
        echo Then run this script again.
        pause
        exit /b 1
    )
    echo       Dependencies installed
) else (
    echo       Dependencies already installed
)
echo.

REM Final message
echo ========================================
echo    Starting TRUTHSCAN...
echo ========================================
echo.
echo The app will open in your browser at:
echo   http://localhost:8501
echo.
echo Press Ctrl+C to stop the server
echo.

REM Start Streamlit
streamlit run app.py

pause