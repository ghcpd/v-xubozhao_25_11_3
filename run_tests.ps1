# Run tests for upgraded dependencies (Windows)
# This script activates the virtual environment and runs the test suite

Write-Host "==========================================" -ForegroundColor Cyan
Write-Host "Dependency Validation Test Runner" -ForegroundColor Cyan
Write-Host "==========================================" -ForegroundColor Cyan
Write-Host ""

# Check if virtual environment exists
$venvDir = "venv"
if (-not (Test-Path $venvDir)) {
    Write-Host "❌ Error: Virtual environment not found!" -ForegroundColor Red
    Write-Host "Please run .\setup.ps1 first to set up the environment." -ForegroundColor Yellow
    exit 1
}

# Activate virtual environment
Write-Host "Activating virtual environment..."
$activateScript = Join-Path $venvDir "Scripts\Activate.ps1"

if (-not (Test-Path $activateScript)) {
    Write-Host "❌ Error: Could not find activation script!" -ForegroundColor Red
    exit 1
}

& $activateScript

if ($LASTEXITCODE -ne 0) {
    Write-Host "❌ Error: Failed to activate virtual environment!" -ForegroundColor Red
    exit 1
}

Write-Host "✓ Virtual environment activated" -ForegroundColor Green
Write-Host ""

# Check if test file exists
if (-not (Test-Path "test_dependencies.py")) {
    Write-Host "❌ Error: test_dependencies.py not found!" -ForegroundColor Red
    exit 1
}

# Run tests
Write-Host "Running dependency validation tests..." -ForegroundColor Cyan
Write-Host ""

python test_dependencies.py

$testExitCode = $LASTEXITCODE

Write-Host ""
Write-Host "==========================================" -ForegroundColor Cyan
Write-Host "Test Execution Complete" -ForegroundColor Cyan
Write-Host "==========================================" -ForegroundColor Cyan
Write-Host ""

if ($testExitCode -eq 0) {
    Write-Host "✅ All tests passed successfully!" -ForegroundColor Green
    Write-Host ""
    Write-Host "Your upgraded dependencies are working correctly." -ForegroundColor Green
    Write-Host "You can now proceed with deploying to staging." -ForegroundColor Green
} else {
    Write-Host "❌ Some tests failed!" -ForegroundColor Red
    Write-Host ""
    Write-Host "Please review the test output above for details." -ForegroundColor Yellow
    Write-Host "Fix any issues before deploying to staging." -ForegroundColor Yellow
}

Write-Host ""
exit $testExitCode
