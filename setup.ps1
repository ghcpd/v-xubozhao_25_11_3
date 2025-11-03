# Setup script for dependency upgrade testing (Windows)
# This script creates a virtual environment and installs upgraded dependencies

Write-Host "==========================================" -ForegroundColor Cyan
Write-Host "Dependency Upgrade Setup Script (Windows)" -ForegroundColor Cyan
Write-Host "==========================================" -ForegroundColor Cyan
Write-Host ""

# Check Python version
$pythonCmd = $null
$requiredVersion = [version]"3.10.0"

foreach ($cmd in @("python", "python3", "py")) {
    try {
        $version = & $cmd --version 2>&1 | Select-String -Pattern "Python (\d+\.\d+\.\d+)" | ForEach-Object { $_.Matches.Groups[1].Value }
        if ($version) {
            $parsedVersion = [version]$version
            if ($parsedVersion -ge $requiredVersion) {
                $pythonCmd = $cmd
                Write-Host "✓ Found: Python $version" -ForegroundColor Green
                break
            }
        }
    } catch {
        continue
    }
}

if (-not $pythonCmd) {
    Write-Host "❌ Error: Python 3.10+ not found!" -ForegroundColor Red
    Write-Host "Please install Python 3.10 or higher from https://www.python.org/" -ForegroundColor Yellow
    exit 1
}

Write-Host ""

# Create virtual environment
$venvDir = "venv"
if (Test-Path $venvDir) {
    Write-Host "⚠️  Virtual environment already exists. Removing..." -ForegroundColor Yellow
    Remove-Item -Recurse -Force $venvDir
}

Write-Host "Creating virtual environment..."
& $pythonCmd -m venv $venvDir

if ($LASTEXITCODE -ne 0) {
    Write-Host "❌ Error: Failed to create virtual environment!" -ForegroundColor Red
    exit 1
}

Write-Host "✓ Virtual environment created: $venvDir" -ForegroundColor Green
Write-Host ""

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

# Upgrade pip
Write-Host "Upgrading pip..."
python -m pip install --upgrade pip setuptools wheel --quiet

if ($LASTEXITCODE -ne 0) {
    Write-Host "⚠️  Warning: pip upgrade had issues, but continuing..." -ForegroundColor Yellow
}

Write-Host "✓ pip upgraded" -ForegroundColor Green
Write-Host ""

# Install dependencies
Write-Host "Installing upgraded dependencies..." -ForegroundColor Cyan
Write-Host "This may take a few minutes..." -ForegroundColor Cyan
Write-Host ""

python -m pip install -r requirements.txt

if ($LASTEXITCODE -ne 0) {
    Write-Host "❌ Error: Failed to install dependencies!" -ForegroundColor Red
    exit 1
}

Write-Host ""
Write-Host "✓ All dependencies installed successfully!" -ForegroundColor Green
Write-Host ""

# Display installed versions
Write-Host "==========================================" -ForegroundColor Cyan
Write-Host "Installed Package Versions" -ForegroundColor Cyan
Write-Host "==========================================" -ForegroundColor Cyan
python -m pip list | Select-String -Pattern "Flask|requests|pandas|numpy|scikit-learn|jinja2|urllib3|SQLAlchemy"
Write-Host ""

Write-Host "==========================================" -ForegroundColor Cyan
Write-Host "Setup Complete!" -ForegroundColor Green
Write-Host "==========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Next steps:" -ForegroundColor Yellow
Write-Host "1. Run tests: .\run_tests.ps1" -ForegroundColor White
Write-Host "2. Or manually: .\venv\Scripts\Activate.ps1 and then python test_dependencies.py" -ForegroundColor White
Write-Host ""
Write-Host "To activate the environment later:" -ForegroundColor Yellow
Write-Host "  .\venv\Scripts\Activate.ps1" -ForegroundColor White
Write-Host ""
