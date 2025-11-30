# GameDay Mindset - Stop Script
# Double-click this file or right-click and select "Run with PowerShell" to stop the app

Write-Host "🛑 Stopping GameDay Mindset..." -ForegroundColor Yellow
Write-Host ""

# Find all Python processes and check their command lines
$pythonProcesses = Get-Process python, pythonw -ErrorAction SilentlyContinue
$streamlitProcesses = @()

foreach ($proc in $pythonProcesses) {
    try {
        $cmdLine = (Get-CimInstance Win32_Process -Filter "ProcessId = $($proc.Id)").CommandLine
        if ($cmdLine -and ($cmdLine -like "*streamlit*" -or $cmdLine -like "*app.py*")) {
            $streamlitProcesses += $proc
        }
    } catch {
        # If we can't get command line, skip this process
    }
}

if ($streamlitProcesses.Count -eq 0) {
    Write-Host "ℹ️  No running Streamlit processes found." -ForegroundColor Blue
    Write-Host "   The app might already be stopped." -ForegroundColor Blue
} else {
    Write-Host "Found $($streamlitProcesses.Count) Streamlit process(es) to stop:" -ForegroundColor Blue
    foreach ($proc in $streamlitProcesses) {
        Write-Host "   - Stopping process: $($proc.ProcessName) (ID: $($proc.Id))" -ForegroundColor Yellow
        try {
            Stop-Process -Id $proc.Id -Force -ErrorAction Stop
            Write-Host "   ✅ Stopped successfully" -ForegroundColor Green
        } catch {
            Write-Host "   ❌ Error stopping process: $_" -ForegroundColor Red
        }
    }
    Write-Host ""
    Write-Host "✅ All Streamlit processes have been stopped!" -ForegroundColor Green
}

Write-Host ""
Write-Host "Press any key to exit..." -ForegroundColor Yellow
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")

