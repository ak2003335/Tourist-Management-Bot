@echo off
echo 🚀 Setting up Corporate Tour Management System...
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://python.org
    pause
    exit /b 1
)

echo ✅ Python found
echo.

REM Install dependencies
echo 📦 Installing dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo ❌ Failed to install dependencies
    pause
    exit /b 1
)

echo ✅ Dependencies installed
echo.

REM Check if .env file exists and has API key
if not exist ".env" (
    echo ⚠️  .env file not found, creating from template...
    copy ".env" ".env.backup" >nul 2>&1
    echo # Google AI Configuration > .env
    echo GOOGLE_API_KEY=your_api_key_here >> .env
    echo GOOGLE_CLOUD_PROJECT=lunar-nuance-485719-s5 >> .env
    echo. >> .env
    echo # System Configuration >> .env
    echo DEFAULT_BUDGET_LIMIT=5000.0 >> .env
    echo DEFAULT_CURRENCY=USD >> .env
    echo APPROVAL_THRESHOLD=2000.0 >> .env
    echo. >> .env
    echo # Service Endpoints >> .env
    echo BOOKING_AGENT_URL=http://localhost:8001 >> .env
    echo MCP_SERVER_URL=http://localhost:8000 >> .env
    echo. >> .env
    echo # Security >> .env
    echo MFA_ENABLED=true >> .env
    echo PASSPORT_ACCESS_LEVEL=restricted >> .env
)

REM Check if API key is configured
findstr /C:"your_api_key_here" .env >nul
if not errorlevel 1 (
    echo.
    echo ⚠️  IMPORTANT: Please configure your Google API key in .env file
    echo.
    echo 1. Get your API key from: https://aistudio.google.com/apikey
    echo 2. Edit .env file and replace 'your_api_key_here' with your actual API key
    echo 3. Save the file and run this setup again
    echo.
    pause
    exit /b 0
)

echo ✅ Environment configured
echo.

REM Run tests
echo 🧪 Running system tests...
python test.py
if errorlevel 1 (
    echo ⚠️  Some tests failed, but system may still work
) else (
    echo ✅ All tests passed
)

echo.
echo 🎉 Setup complete! 
echo.
echo To start the system:
echo   python main.py
echo.
echo To run tests:
echo   python test.py
echo.
pause