#!/bin/bash
# Build script for Airport CSV Manager - macOS
# Creates a portable application bundle using PyInstaller

set -e  # Exit on any error

# Script configuration
APP_NAME="AirportReport"
MAIN_SCRIPT="src/app.py"
DATA_FILE="data/sample_data.csv"

# Color codes for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
CYAN='\033[0;36m'
NC='\033[0m' # No Color

echo -e "${CYAN}🏗️  Building Airport CSV Manager for macOS...${NC}"

# Check if we're in the right directory
if [ ! -f "$MAIN_SCRIPT" ]; then
    echo -e "${RED}❌ Main script not found: $MAIN_SCRIPT${NC}"
    echo "Please run this script from the project root directory."
    exit 1
fi

# Parse command line arguments
CLEAN=false
VERBOSE=false

while [[ $# -gt 0 ]]; do
    case $1 in
        --clean)
            CLEAN=true
            shift
            ;;
        --verbose)
            VERBOSE=true
            shift
            ;;
        *)
            echo "Unknown option $1"
            exit 1
            ;;
    esac
done

# Clean previous builds if requested
if [ "$CLEAN" = true ] && [ -d "build" ]; then
    echo -e "${YELLOW}🧹 Cleaning previous build artifacts...${NC}"
    rm -rf build dist *.spec
fi

# Create and activate virtual environment
echo -e "${GREEN}🐍 Setting up Python environment...${NC}"
if [ ! -d ".venv" ]; then
    python3 -m venv .venv
fi

source .venv/bin/activate
echo "✅ Virtual environment activated"

# Upgrade pip and install dependencies
echo -e "${GREEN}📦 Installing dependencies...${NC}"
python -m pip install --upgrade pip --quiet
pip install pyinstaller --quiet

# Use macOS-specific requirements if available, fallback to regular requirements
if [ -f "requirements-mac.txt" ]; then
    pip install -r requirements-mac.txt --quiet
    echo "✅ macOS dependencies installed successfully"
else
    pip install -r requirements.txt --quiet
    echo "✅ Dependencies installed successfully"
fi

# Prepare PyInstaller arguments
PYINSTALLER_ARGS=(
    --noconfirm
    --clean
    --windowed
    --name "$APP_NAME"
)

# Add data files if they exist
if [ -f "$DATA_FILE" ]; then
    PYINSTALLER_ARGS+=(--add-data "$DATA_FILE:.")
    echo "✅ Found data file: $DATA_FILE"
else
    echo -e "${YELLOW}⚠️  Data file not found: $DATA_FILE${NC}"
fi

# Add verbose flag if requested
if [ "$VERBOSE" = true ]; then
    PYINSTALLER_ARGS+=(--debug all)
fi

# Add main script
PYINSTALLER_ARGS+=("$MAIN_SCRIPT")

# Build the executable
echo -e "${GREEN}🔨 Building application with PyInstaller...${NC}"
echo "Arguments: ${PYINSTALLER_ARGS[*]}"

if pyinstaller "${PYINSTALLER_ARGS[@]}"; then
    echo -e "${GREEN}✅ Build completed successfully!${NC}"
else
    echo -e "${RED}❌ Build failed${NC}"
    exit 1
fi

# Verify the build
APP_PATH="dist/$APP_NAME.app"
if [ -d "$APP_PATH" ]; then
    APP_SIZE=$(du -sh "$APP_PATH" | cut -f1)
    
    echo -e "${GREEN}🎉 Build successful!${NC}"
    echo "📍 Application location: $APP_PATH"
    echo "📏 Application size: $APP_SIZE"
    echo ""
    echo -e "${CYAN}📁 Distribution contents:${NC}"
    ls -la dist/
    echo ""
    echo -e "${YELLOW}🚀 To test the application:${NC}"
    echo "   open $APP_PATH"
    echo ""
    echo -e "${YELLOW}📦 To distribute:${NC}"
    echo "   Copy the '$APP_PATH' bundle to the target system"
    echo "   Or create a DMG: hdiutil create -volname '$APP_NAME' -srcfolder dist -ov -format UDZO $APP_NAME.dmg"
    
else
    echo -e "${RED}❌ Application bundle not found at expected location: $APP_PATH${NC}"
    exit 1
fi

echo -e "${GREEN}✅ macOS build complete!${NC}"