# AgroPredict - starts ML, API, and Streamlit in separate windows (they stay running).
$ErrorActionPreference = "Stop"
$Root = $PSScriptRoot
$Python = (Get-Command python -ErrorAction Stop).Source

Write-Host "AgroPredict launcher (persistent windows)" -ForegroundColor Green
Write-Host "Root: $Root"

try {
    $tcp = New-Object System.Net.Sockets.TcpClient
    $tcp.Connect("127.0.0.1", 27017)
    $tcp.Close()
    Write-Host "MongoDB: OK on 127.0.0.1:27017" -ForegroundColor Green
} catch {
    Write-Host "WARNING: MongoDB not on 127.0.0.1:27017 - login will fail until Mongo runs." -ForegroundColor Yellow
}

$ml = Join-Path $Root "ml_model"
$be = Join-Path $Root "backend"
$fe = Join-Path $Root "frontend"
$envFile = Join-Path $Root ".env"
if (Test-Path $envFile) {
    Copy-Item $envFile (Join-Path $be ".env") -Force -ErrorAction SilentlyContinue
}

Write-Host "Installing Python dependencies (if needed)..." -ForegroundColor Cyan
& $Python -m pip install -q -r (Join-Path $Root "ml_model\requirements.txt")
& $Python -m pip install -q -r (Join-Path $Root "backend\requirements.txt")
& $Python -m pip install -q -r (Join-Path $Root "frontend\requirements.txt")

# New cmd window per service so they keep running after this script exits
Start-Process cmd.exe -ArgumentList @(
    "/k",
    "cd /d `"$ml`" && `"$Python`" -m uvicorn app:app --host 127.0.0.1 --port 8000"
) -WindowStyle Normal

Start-Sleep -Seconds 3

Start-Process cmd.exe -ArgumentList @(
    "/k",
    "cd /d `"$be`" && `"$Python`" -m uvicorn main:app --host 127.0.0.1 --port 5000"
) -WindowStyle Normal

Start-Sleep -Seconds 4

Start-Process cmd.exe -ArgumentList @(
    "/k",
    "cd /d `"$fe`" && set AGRO_API_URL=http://127.0.0.1:5000&& set AGRO_ML_URL=http://127.0.0.1:8000&& `"$Python`" -m streamlit run app.py --server.port 8501 --server.address 127.0.0.1 --browser.gatherUsageStats false"
) -WindowStyle Normal

Write-Host "Waiting for Streamlit (up to 45s)..." -ForegroundColor Cyan
$deadline = (Get-Date).AddSeconds(45)
do {
    Start-Sleep -Seconds 1
    try {
        $r = Invoke-WebRequest -Uri "http://127.0.0.1:8501" -UseBasicParsing -TimeoutSec 2 -ErrorAction Stop
        if ($r.StatusCode -eq 200) { break }
    } catch { }
} while ((Get-Date) -lt $deadline)

Start-Process "http://127.0.0.1:8501/"
Write-Host ""
Write-Host "Open: http://127.0.0.1:8501" -ForegroundColor Green
Write-Host "Keep the three command windows open. Close them to stop the servers." -ForegroundColor DarkGray
