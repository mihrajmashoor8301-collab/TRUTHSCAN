# TRUTHSCAN Windows Launcher Script (PowerShell)
# Right-click and "Run with PowerShell" or run in PowerShell
# Version: 1.1.0

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "   TRUTHSCAN - Digital Forensics" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Check if Python is installed
try {
    $pythonVersion = & python --version 2>&1
    Write-Host "[1/4] Checking Python..." -ForegroundColor Green
    Write-Host "      $pythonVersion found" -ForegroundColor Gray
} catch {
    Write-Host "ERROR: Python is not installed or not in PATH." -ForegroundColor Red
    Write-Host ""
    Write-Host "Please install Python from:" -ForegroundColor Yellow
    Write-Host "  https://www.python.org/downloads/" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "Important: Check 'Add Python to PATH' during installation." -ForegroundColor Yellow
    Read-Host "Press Enter to exit"
    exit 1
}
Write-Host ""

# Check if ffmpeg is installed
Write-Host "[2/4] Checking ffmpeg..." -ForegroundColor Green
$ffmpegFound = Get-Command ffmpeg -ErrorAction SilentlyContinue
if ($ffmpegFound) {
    Write-Host "      ffmpeg found" -ForegroundColor Gray
} else {
    Write-Host "WARNING: ffmpeg is not installed." -ForegroundColor Yellow
    Write-Host ""
    Write-Host "ffmpeg is required for MP3, OGG, FLAC, and other audio formats." -ForegroundColor Yellow
    Write-Host "WAV files will work without it." -ForegroundColor Yellow
    Write-Host ""
    Write-Host "To install ffmpeg:" -ForegroundColor Yellow
    Write-Host "  winget install ffmpeg" -ForegroundColor Yellow
    Write-Host "  or" -ForegroundColor Yellow
    Write-Host "  choco install ffmpeg" -ForegroundColor Yellow
    Write-Host "  or download from: https://ffmpeg.org/download.html" -ForegroundColor Yellow
    Write-Host ""
}
Write-Host ""

# Check if virtual environment exists
Write-Host "[3/4] Setting up virtual environment..." -ForegroundColor Green
if (-not (Test-Path "venv")) {
    Write-Host "      Creating virtual environment..." -ForegroundColor Gray
    & python -m venv venv
    if ($LASTEXITCODE -ne 0) {
        Write-Host "ERROR: Failed to create virtual environment." -ForegroundColor Red
        Write-Host ""
        Write-Host "Try running this script as Administrator." -ForegroundColor Yellow
        Read-Host "Press Enter to exit"
        exit 1
    }
    Write-Host "      Virtual environment created" -ForegroundColor Gray
} else {
    Write-Host "      Virtual environment exists" -ForegroundColor Gray
}
Write-Host ""

# Activate virtual environment
& .\venv\Scripts\Activate.ps1

# Check if dependencies are installed
Write-Host "[4/4] Checking dependencies..." -ForegroundColor Green
& python -c "import streamlit" 2>&1 | Out-Null
if ($LASTEXITCODE -ne 0) {
    Write-Host "      Installing dependencies (this may take a minute)..." -ForegroundColor Gray
    & pip install -r requirements.txt
    if ($LASTEXITCODE -ne 0) {
        Write-Host "ERROR: Failed to install dependencies." -ForegroundColor Red
        Write-Host ""
        Write-Host "Try running: pip install --upgrade pip" -ForegroundColor Yellow
        Write-Host "Then run this script again." -ForegroundColor Yellow
        Read-Host "Press Enter to exit"
        exit 1
    }
    Write-Host "      Dependencies installed" -ForegroundColor Gray
} else {
    Write-Host "      Dependencies already installed" -ForegroundColor Gray
}
Write-Host ""

# Final message
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "   Starting TRUTHSCAN..." -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "The app will open in your browser at:" -ForegroundColor Green
Write-Host "  http://localhost:8501" -ForegroundColor White
Write-Host ""
Write-Host "Press Ctrl+C to stop the server" -ForegroundColor Yellow
Write-Host ""

# Start Streamlit
& streamlit run app.py