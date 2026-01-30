@echo off
echo 🚀 Corporate Tour Management System
echo =====================================
echo.

REM Check if setup has been run
if not exist ".env" (
    echo ⚠️  System not configured. Running setup first...
    call setup.bat
    if errorlevel 1 exit /b 1
)

REM Check if API key is configured
findstr /C:"your_api_key_here" .env >nul
if not errorlevel 1 (
    echo ❌ Google API key not configured
    echo 💡 Please edit .env file and add your API key
    echo 🔗 Get your key from: https://aistudio.google.com/apikey
    pause
    exit /b 1
)

echo ✅ System configured and ready
echo.
echo Choose an option:
echo   1. Run Full System Demo (Recommended for clients)
echo   2. Run System Tests
echo   3. Start Interactive System
echo.
set /p choice="Enter your choice (1-3): "

if "%choice%"=="1" (
    echo.
    echo 🎯 Starting Client Demo...
    python demo.py
) else if "%choice%"=="2" (
    echo.
    echo 🧪 Running System Tests...
    python test.py
) else if "%choice%"=="3" (
    echo.
    echo 🤖 Starting Interactive System...
    python main.py
) else (
    echo Invalid choice. Please run again.
    pause
    exit /b 1
)

echo.
echo ✅ Session completed
pause