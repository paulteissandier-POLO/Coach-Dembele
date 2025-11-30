# GameDay Mindset - Install and Run Script
# This PowerShell script will install all dependencies and run the Streamlit app

Write-Host "🏈 GameDay Mindset - Installing and Starting..." -ForegroundColor Green
Write-Host "👨‍🏫 Coach Dembélé is getting ready to train you!" -ForegroundColor Yellow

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
    Write-Host "Press any key to exit..." -ForegroundColor Yellow
    $null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
    exit 1
}

# Check if we're in the right directory
Write-Host "🔍 Checking project files..." -ForegroundColor Blue
if (-not (Test-Path "app.py")) {
    Write-Host "❌ app.py not found! Please run this script from the project directory." -ForegroundColor Red
    Write-Host "Current directory: $(Get-Location)" -ForegroundColor Yellow
    Write-Host "Press any key to exit..." -ForegroundColor Yellow
    $null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
    exit 1
}

# Install requirements
Write-Host "📦 Installing required packages..." -ForegroundColor Blue
pip install -r requirements.txt

Write-Host "🤖 Installing AI dependencies..." -ForegroundColor Blue
pip install scikit-learn numpy

if ($LASTEXITCODE -eq 0) {
    Write-Host "✅ All packages installed successfully!" -ForegroundColor Green
} else {
    Write-Host "❌ Error installing packages. Please check your internet connection." -ForegroundColor Red
    Write-Host "Press any key to exit..." -ForegroundColor Yellow
    $null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
    exit 1
}

# Run the Streamlit app
Write-Host "🚀 Starting GameDay Mindset app..." -ForegroundColor Green
Write-Host "📱 The app will open in your default web browser." -ForegroundColor Yellow
Write-Host "🔄 To stop the app, press Ctrl+C in this terminal." -ForegroundColor Yellow

streamlit run app.py
