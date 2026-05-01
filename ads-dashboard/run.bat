@echo off
setlocal
cd /d "%~dp0"

echo ============================================
echo   Ads Audit Dashboard
echo ============================================
echo.

:: Check Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python not found. Install from https://python.org
    pause
    exit /b 1
)

echo Python found:
python --version
echo.

:: Install / upgrade dependencies
echo Installing dependencies (this may take a minute on first run)...
python -m pip install -r backend\requirements.txt --disable-pip-version-check
if %errorlevel% neq 0 (
    echo.
    echo ERROR: Dependency install failed. See errors above.
    pause
    exit /b 1
)

echo.
echo Dependencies OK.
echo.

:: Copy .env if it doesn't exist yet
if not exist .env (
    copy .env.example .env >nul
    echo NOTE: Created .env from template. Edit .env with your API credentials.
    echo.
)

echo ============================================
echo  Dashboard: http://localhost:8000
echo  Press Ctrl+C to stop the server
echo ============================================
echo.

:: Run from backend folder using python -m to avoid PATH issues
cd backend
python -m uvicorn main:app --host 0.0.0.0 --port 8000 --reload

echo.
echo Server stopped.
pause
