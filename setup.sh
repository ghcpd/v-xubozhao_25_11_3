#!/bin/bash
# Setup script for dependency upgrade testing
# This script creates a virtual environment and installs upgraded dependencies

set -e  # Exit on error

echo "=========================================="
echo "Dependency Upgrade Setup Script"
echo "=========================================="
echo ""

# Check Python version
PYTHON_CMD=""
if command -v python3.10 &> /dev/null; then
    PYTHON_CMD="python3.10"
elif command -v python3.11 &> /dev/null; then
    PYTHON_CMD="python3.11"
elif command -v python3.12 &> /dev/null; then
    PYTHON_CMD="python3.12"
elif command -v python3 &> /dev/null; then
    PYTHON_VERSION=$(python3 --version | cut -d' ' -f2 | cut -d'.' -f1-2)
    if [ "$(echo "$PYTHON_VERSION >= 3.10" | bc)" -eq 1 ]; then
        PYTHON_CMD="python3"
    fi
fi

if [ -z "$PYTHON_CMD" ]; then
    echo "❌ Error: Python 3.10+ not found!"
    echo "Please install Python 3.10 or higher."
    exit 1
fi

PYTHON_VERSION=$($PYTHON_CMD --version)
echo "✓ Found: $PYTHON_VERSION"
echo ""

# Create virtual environment
VENV_DIR="venv"
if [ -d "$VENV_DIR" ]; then
    echo "⚠️  Virtual environment already exists. Removing..."
    rm -rf "$VENV_DIR"
fi

echo "Creating virtual environment..."
$PYTHON_CMD -m venv "$VENV_DIR"
echo "✓ Virtual environment created: $VENV_DIR"
echo ""

# Activate virtual environment
echo "Activating virtual environment..."
if [ -f "$VENV_DIR/bin/activate" ]; then
    source "$VENV_DIR/bin/activate"
elif [ -f "$VENV_DIR/Scripts/activate" ]; then
    source "$VENV_DIR/Scripts/activate"
else
    echo "❌ Error: Could not find activation script!"
    exit 1
fi
echo "✓ Virtual environment activated"
echo ""

# Upgrade pip
echo "Upgrading pip..."
python -m pip install --upgrade pip setuptools wheel > /dev/null 2>&1
echo "✓ pip upgraded"
echo ""

# Install dependencies
echo "Installing upgraded dependencies..."
echo "This may take a few minutes..."
echo ""

pip install -r requirements.txt

echo ""
echo "✓ All dependencies installed successfully!"
echo ""

# Display installed versions
echo "=========================================="
echo "Installed Package Versions"
echo "=========================================="
pip list | grep -E "Flask|requests|pandas|numpy|scikit-learn|jinja2|urllib3|SQLAlchemy"
echo ""

echo "=========================================="
echo "Setup Complete!"
echo "=========================================="
echo ""
echo "Next steps:"
echo "1. Run tests: ./run_tests.sh"
echo "2. Or manually: source venv/bin/activate && python test_dependencies.py"
echo ""
echo "To activate the environment later:"
echo "  source venv/bin/activate   (Linux/Mac)"
echo "  venv\\Scripts\\activate     (Windows)"
echo ""
