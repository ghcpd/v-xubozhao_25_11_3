#!/bin/bash
# Run tests for upgraded dependencies
# This script activates the virtual environment and runs the test suite

set -e  # Exit on error

echo "=========================================="
echo "Dependency Validation Test Runner"
echo "=========================================="
echo ""

# Check if virtual environment exists
VENV_DIR="venv"
if [ ! -d "$VENV_DIR" ]; then
    echo "❌ Error: Virtual environment not found!"
    echo "Please run ./setup.sh first to set up the environment."
    exit 1
fi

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

# Check if test file exists
if [ ! -f "test_dependencies.py" ]; then
    echo "❌ Error: test_dependencies.py not found!"
    exit 1
fi

# Run tests
echo "Running dependency validation tests..."
echo ""

python test_dependencies.py

TEST_EXIT_CODE=$?

echo ""
echo "=========================================="
echo "Test Execution Complete"
echo "=========================================="
echo ""

if [ $TEST_EXIT_CODE -eq 0 ]; then
    echo "✅ All tests passed successfully!"
    echo ""
    echo "Your upgraded dependencies are working correctly."
    echo "You can now proceed with deploying to staging."
else
    echo "❌ Some tests failed!"
    echo ""
    echo "Please review the test output above for details."
    echo "Fix any issues before deploying to staging."
fi

echo ""
exit $TEST_EXIT_CODE
