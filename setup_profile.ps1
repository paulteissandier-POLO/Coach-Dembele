# PowerShell script to set up environment variables permanently
Write-Host "Setting up Supabase environment variables..." -ForegroundColor Green

# Set environment variables for current session
$env:SUPABASE_URL = "https://jovszpvojgivkgjhllkp.supabase.co"
$env:SUPABASE_ANON_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImpvdnN6cHZvamdpdmtnamhsbGtwIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NTg4NzYwNzYsImV4cCI6MjA3NDQ1MjA3Nn0.gHJt3ZJssCGJkWFLTACmUTWSRTpCNHYF6C-q8bxHIcg"

Write-Host "Environment variables set for this session!" -ForegroundColor Green
Write-Host "SUPABASE_URL: $env:SUPABASE_URL" -ForegroundColor Yellow
Write-Host "SUPABASE_ANON_KEY: $($env:SUPABASE_ANON_KEY.Substring(0,20))..." -ForegroundColor Yellow

Write-Host "`nTo make these permanent:" -ForegroundColor Cyan
Write-Host "1. Go to System Properties > Environment Variables" -ForegroundColor White
Write-Host "2. Add SUPABASE_URL and SUPABASE_ANON_KEY as user variables" -ForegroundColor White
Write-Host "3. Restart your computer" -ForegroundColor White

Write-Host "`nStarting Training Ground app..." -ForegroundColor Green
python -m streamlit run app_supabase.py




