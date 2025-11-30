# GameDay Mindset - Run Script
# Double-click this file or right-click and select "Run with PowerShell" to start the app

Write-Host "🏈 GameDay Mindset - Starting..." -ForegroundColor Green
Write-Host "👨‍🏫 Coach Dembélé is ready to train you!" -ForegroundColor Yellow
Write-Host ""

# Change to the script's directory
$scriptPath = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $scriptPath

# Check if Python is installed
Write-Host "🔍 Checking for Python..." -ForegroundColor Blue
try {
    $pythonVersion = python --version 2>&1
    if ($LASTEXITCODE -eq 0) {
        Write-Host "✅ Python found: $pythonVersion" -ForegroundColor Green
    } else {
        throw "Python not found"
    }
} catch {
    Write-Host "❌ Python not found! Please install Python 3.10+ first." -ForegroundColor Red
    Write-Host "Download from: https://www.python.org/downloads/" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "Press any key to exit..." -ForegroundColor Yellow
    $null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
    exit 1
}

# Check if app.py exists
if (-not (Test-Path "app.py")) {
    Write-Host "❌ app.py not found! Please make sure you're in the project directory." -ForegroundColor Red
    Write-Host "Press any key to exit..." -ForegroundColor Yellow
    $null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
    exit 1
}

# Run the Streamlit app
Write-Host "🚀 Launching Streamlit app..." -ForegroundColor Green
Write-Host "📱 The app will open in your default web browser." -ForegroundColor Yellow
Write-Host "🔄 To stop the app, close this window or run stop.ps1" -ForegroundColor Yellow
Write-Host ""

streamlit run app.py




