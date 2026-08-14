@echo off
REM Policy & Claims Copilot - Complete Setup & PowerPoint Generator
REM This script will install Python, dependencies, and generate the PowerPoint presentation

echo.
echo =======================================================================
echo         Policy & Claims Copilot - Complete Setup Script
echo =======================================================================
echo.

REM Step 1: Check if Python is installed
echo [1/5] Checking for Python installation...
python --version >nul 2>&1
if %errorlevel% equ 0 (
    echo ✓ Python found!
    python --version
) else (
    echo.
    echo ✗ Python is NOT installed on your system
    echo.
    echo Please install Python 3.9+ from: https://www.python.org/downloads/
    echo.
    echo During installation:
    echo   1. CHECK "Add Python to PATH" (IMPORTANT!)
    echo   2. Choose "Install Now" or "Customize"
    echo   3. Complete installation
    echo.
    echo After installing Python, run this script again.
    echo.
    pause
    exit /b 1
)

REM Step 2: Upgrade pip
echo.
echo [2/5] Upgrading pip...
python -m pip install --upgrade pip -q
if %errorlevel% equ 0 (
    echo ✓ pip upgraded
) else (
    echo ✗ Failed to upgrade pip
    pause
    exit /b 1
)

REM Step 3: Install requirements
echo.
echo [3/5] Installing dependencies from requirements.txt...
pip install -r requirements.txt -q
if %errorlevel% equ 0 (
    echo ✓ All dependencies installed
) else (
    echo ✗ Failed to install dependencies
    pause
    exit /b 1
)

REM Step 4: Install python-pptx specifically
echo.
echo [4/5] Installing python-pptx for PowerPoint generation...
pip install python-pptx -q
if %errorlevel% equ 0 (
    echo ✓ python-pptx installed
) else (
    echo ✗ Failed to install python-pptx
    pause
    exit /b 1
)

REM Step 5: Generate PowerPoint
echo.
echo [5/5] Generating PowerPoint presentation...
echo This may take a moment...
echo.
python generate_presentation.py
if %errorlevel% equ 0 (
    echo.
    echo =======================================================================
    echo ✓ SUCCESS! PowerPoint presentation created!
    echo =======================================================================
    echo.
    echo File created: Policy_Claims_Copilot_Presentation.pptx
    echo.
    echo Next steps:
    echo   1. The PowerPoint file is ready in this directory
    echo   2. Run the Streamlit app: streamlit run app.py
    echo   3. Upload a policy PDF and test the application
    echo.
    pause
) else (
    echo.
    echo ✗ Failed to generate PowerPoint
    echo.
    echo Troubleshooting:
    echo   1. Make sure python-pptx is installed: pip install python-pptx
    echo   2. Check that generate_presentation.py is in this directory
    echo   3. Try running manually: python generate_presentation.py
    echo.
    pause
    exit /b 1
)
