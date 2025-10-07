@echo off
REM Windows Server Deployment Script for Script Runner
REM Run this as Administrator

echo ========================================
echo  Script Runner - Windows Deployment
echo ========================================
echo.

REM Check if running as administrator
net session >nul 2>&1
if %errorLevel% neq 0 (
    echo ERROR: This script must be run as Administrator
    echo Right-click and select "Run as administrator"
    pause
    exit /b 1
)

echo [1/6] Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://python.org
    pause
    exit /b 1
)
echo Python is installed.

echo.
echo [2/6] Installing Python dependencies...
pip install -r requirements_production.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)

echo.
echo [3/6] Creating application directory...
set APP_DIR=C:\ScriptRunner
if not exist "%APP_DIR%" mkdir "%APP_DIR%"
if not exist "%APP_DIR%\data" mkdir "%APP_DIR%\data"
if not exist "%APP_DIR%\logs" mkdir "%APP_DIR%\logs"
if not exist "%APP_DIR%\temp_scripts" mkdir "%APP_DIR%\temp_scripts"

echo.
echo [4/6] Copying application files...
copy app_production.py "%APP_DIR%\app.py"
xcopy /E /I templates "%APP_DIR%\templates"
copy requirements_production.txt "%APP_DIR%\"

echo.
echo [5/6] Creating environment configuration...
echo SECRET_KEY=your-secret-key-change-this > "%APP_DIR%\.env"
echo FLASK_DEBUG=False >> "%APP_DIR%\.env"
echo HOST=0.0.0.0 >> "%APP_DIR%\.env"
echo PORT=5000 >> "%APP_DIR%\.env"
echo DATABASE_PATH=%APP_DIR%\data\script_runner.db >> "%APP_DIR%\.env"
echo ADMIN_PASSWORD=admin123 >> "%APP_DIR%\.env"

echo.
echo [6/6] Creating startup script...
echo @echo off > "%APP_DIR%\start_production.bat"
echo cd /d "%APP_DIR%" >> "%APP_DIR%\start_production.bat"
echo echo Starting Script Runner in production mode... >> "%APP_DIR%\start_production.bat"
echo echo Application will be available at: http://localhost:5000 >> "%APP_DIR%\start_production.bat"
echo echo Press Ctrl+C to stop >> "%APP_DIR%\start_production.bat"
echo python app.py >> "%APP_DIR%\start_production.bat"
echo pause >> "%APP_DIR%\start_production.bat"

echo.
echo ========================================
echo  Deployment Completed Successfully!
echo ========================================
echo.
echo Application installed to: %APP_DIR%
echo.
echo To start the application:
echo   1. Navigate to %APP_DIR%
echo   2. Double-click start_production.bat
echo   3. Open browser to http://localhost:5000
echo.
echo Default admin credentials:
echo   Username: admin
echo   Password: admin123
echo.
echo IMPORTANT SECURITY NOTES:
echo   - Change the admin password after first login
echo   - Update the SECRET_KEY in %APP_DIR%\.env
echo   - Consider using IIS or nginx as reverse proxy
echo.

REM Option to start immediately
set /p START_NOW="Start the application now? (y/n): "
if /i "%START_NOW%"=="y" (
    echo.
    echo Starting application...
    cd /d "%APP_DIR%"
    start start_production.bat
    echo.
    echo Application started! Opening browser...
    timeout /t 3 >nul
    start http://localhost:5000
)

echo.
echo Press any key to exit...
pause >nul
