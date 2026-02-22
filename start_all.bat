@echo off
REM Start both Backend and Frontend

echo.
echo ======================================
echo   PaperIQ - Starting All Services
echo ======================================
echo.

REM Activate virtual environment
call .venv\Scripts\activate.bat

echo [1/2] Starting FastAPI Backend...
echo Opening backend on http://localhost:8000
start cmd /k "cd /d %cd% && call .venv\Scripts\activate.bat && python -m uvicorn backend.main:app --host 0.0.0.0 --port 8000 --reload"

timeout /t 3 /nobreak

echo [2/2] Starting Streamlit Frontend...
echo Opening frontend on http://localhost:8501
start cmd /k "cd /d %cd% && call .venv\Scripts\activate.bat && streamlit run frontend/streamlit_app_auth.py --server.port=8501"

echo.
echo ======================================
echo   Services Starting...
echo ======================================
echo.
echo Please wait for both windows to fully load...
echo.
echo Frontend: http://localhost:8501
echo Backend API: http://localhost:8000
echo API Docs: http://localhost:8000/docs
echo.
echo Close any window to stop that service.
echo Close both windows to stop all services.
echo.
pause
