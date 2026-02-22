@echo off
REM PaperIQ Setup and Run Script for Windows

echo.
echo ======================================
echo   PaperIQ - Setup and Run Script
echo ======================================
echo.

REM Check if virtual environment exists
if not exist ".venv" (
    echo [1/5] Creating virtual environment...
    python -m venv .venv
    if errorlevel 1 (
        echo ERROR: Failed to create virtual environment
        pause
        exit /b 1
    )
    echo Virtual environment created successfully!
) else (
    echo [1/5] Virtual environment already exists, skipping creation...
)

echo.
echo [2/5] Activating virtual environment...
call .venv\Scripts\activate.bat
if errorlevel 1 (
    echo ERROR: Failed to activate virtual environment
    pause
    exit /b 1
)
echo Virtual environment activated!

echo.
echo [3/5] Installing dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)
echo Dependencies installed successfully!

echo.
echo [4/5] Checking backend module imports...
python -c "from backend.main import compute_features, score_paper; print('✓ Backend modules imported successfully')"
if errorlevel 1 (
    echo WARNING: Backend module check failed, but continuing...
)

echo.
echo ======================================
echo   Setup Complete!
echo ======================================
echo.
echo Next steps:
echo.
echo OPTION 1 - Run Both Backend and Frontend:
echo   Run: start_all.bat
echo.
echo OPTION 2 - Run Separately:
echo   Terminal 1 - Backend (FastAPI):
echo   python -m uvicorn backend.main:app --host 0.0.0.0 --port 8000 --reload
echo.
echo   Terminal 2 - Frontend (Streamlit):
echo   streamlit run frontend/streamlit_app_auth.py --server.port=8501
echo.
echo Access URLs:
echo   Frontend: http://localhost:8501
echo   Backend API: http://localhost:8000
echo   API Docs: http://localhost:8000/docs
echo.
pause
