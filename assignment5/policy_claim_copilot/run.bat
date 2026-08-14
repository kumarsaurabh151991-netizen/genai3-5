@echo off
REM Policy & Claims Copilot - Run Script for Windows
REM This script sets up the environment and runs the Streamlit app

echo === Policy ^& Claims Copilot Setup ===
echo.

echo Checking Python version...
python --version

echo.
echo Installing dependencies...
pip install -r requirements.txt

echo.
echo Starting Streamlit app...
echo The app will open in your browser at http://localhost:8501
echo.

streamlit run app.py
pause
