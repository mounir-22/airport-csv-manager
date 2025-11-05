#!/usr/bin/env pwsh
# Build script for Airport CSV Manager - Windows
# Creates a portable executable using PyInstaller

param(
    [switch]$Clean = $false,
    [switch]$Verbose = $false
)

# Set error handling
$ErrorActionPreference = "Stop"

# Script configuration
$APP_NAME = "AirportReport"
$MAIN_SCRIPT = "src/app.py"
$DATA_FILE = "data/sample_data.csv"

Write-Host "🏗️  Building Airport CSV Manager for Windows..." -ForegroundColor Cyan

# Check if we're in the right directory
if (-not (Test-Path $MAIN_SCRIPT)) {
    Write-Error "❌ Main script not found: $MAIN_SCRIPT"
    Write-Host "Please run this script from the project root directory."
    exit 1
}

# Clean previous builds if requested
if ($Clean -and (Test-Path "build")) {
    Write-Host "🧹 Cleaning previous build artifacts..." -ForegroundColor Yellow
    Remove-Item -Recurse -Force "build", "dist", "*.spec" -ErrorAction SilentlyContinue
}

# Create and activate virtual environment
Write-Host "🐍 Setting up Python environment..." -ForegroundColor Green
if (-not (Test-Path ".venv")) {
    python -m venv .venv
}

try {
    .\.venv\Scripts\Activate.ps1
    Write-Host "✅ Virtual environment activated"
} catch {
    Write-Error "❌ Failed to activate virtual environment: $_"
    exit 1
}

# Upgrade pip and install dependencies
Write-Host "📦 Installing dependencies..." -ForegroundColor Green
try {
    python -m pip install --upgrade pip --quiet
    pip install pyinstaller --quiet
    pip install -r requirements.txt --quiet
    Write-Host "✅ Dependencies installed successfully"
} catch {
    Write-Error "❌ Failed to install dependencies: $_"
    exit 1
}

# Prepare PyInstaller arguments
$pyinstaller_args = @(
    "--noconfirm",
    "--clean", 
    "--windowed",
    "--name", $APP_NAME
)

# Add data files if they exist
if (Test-Path $DATA_FILE) {
    $pyinstaller_args += "--add-data", "$DATA_FILE;."
    Write-Host "✅ Found data file: $DATA_FILE"
} else {
    Write-Warning "⚠️  Data file not found: $DATA_FILE"
}

# Add verbose flag if requested
if ($Verbose) {
    $pyinstaller_args += "--debug", "all"
}

# Add main script
$pyinstaller_args += $MAIN_SCRIPT

# Build the executable
Write-Host "🔨 Building executable with PyInstaller..." -ForegroundColor Green
Write-Host "Arguments: $($pyinstaller_args -join ' ')" -ForegroundColor Gray

try {
    & pyinstaller @pyinstaller_args
    if ($LASTEXITCODE -ne 0) {
        throw "PyInstaller failed with exit code $LASTEXITCODE"
    }
    Write-Host "✅ Build completed successfully!" -ForegroundColor Green
} catch {
    Write-Error "❌ Build failed: $_"
    exit 1
}

# Verify the build
$exe_path = "dist\$APP_NAME\$APP_NAME.exe"
if (Test-Path $exe_path) {
    $exe_size = (Get-Item $exe_path).Length
    $exe_size_mb = [math]::Round($exe_size / 1MB, 2)
    
    Write-Host "🎉 Build successful!" -ForegroundColor Green
    Write-Host "📍 Executable location: $exe_path"
    Write-Host "📏 Executable size: $exe_size_mb MB"
    Write-Host ""
    Write-Host "📁 Distribution contents:" -ForegroundColor Cyan
    Get-ChildItem "dist\$APP_NAME" | ForEach-Object {
        $size = if ($_.PSIsContainer) { "DIR" } else { "$([math]::Round($_.Length / 1KB, 1)) KB" }
        Write-Host "   $($_.Name) ($size)"
    }
    
    Write-Host ""
    Write-Host "🚀 To test the application:" -ForegroundColor Yellow
    Write-Host "   cd dist\$APP_NAME"
    Write-Host "   .\$APP_NAME.exe"
    Write-Host ""
    Write-Host "📦 To distribute:" -ForegroundColor Yellow
    Write-Host "   Copy the entire 'dist\$APP_NAME' folder to the target system"
    
} else {
    Write-Error "❌ Executable not found at expected location: $exe_path"
    exit 1
}

Write-Host "✅ Windows build complete!" -ForegroundColor Green