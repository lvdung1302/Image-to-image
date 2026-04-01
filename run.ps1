# FLUX Image Agent - Run Script (PowerShell)

Write-Host "🚀 Starting FLUX Image Agent..." -ForegroundColor Green

# Check if .env exists
if (-not (Test-Path .env)) {
    Write-Host "⚠️  .env file not found!" -ForegroundColor Yellow
    Write-Host "📝 Creating from .env.example..." -ForegroundColor Cyan
    Copy-Item .env.example .env
    Write-Host "✅ Please edit .env with your API keys before running again" -ForegroundColor Green
    exit 1
}

# Check if virtual environment exists
if (-not (Test-Path .venv)) {
    Write-Host "📦 Creating virtual environment..." -ForegroundColor Cyan
    python -m venv .venv
}

# Activate virtual environment
Write-Host "🔧 Activating virtual environment..." -ForegroundColor Cyan
.\.venv\Scripts\Activate.ps1

# Install dependencies
Write-Host "📥 Installing dependencies..." -ForegroundColor Cyan
pip install -e . --quiet

# Run the server
Write-Host "✨ Starting server on port 8088..." -ForegroundColor Green
Write-Host "📚 API Documentation: http://localhost:8088/docs" -ForegroundColor Cyan
Write-Host ""
python -m app.main
