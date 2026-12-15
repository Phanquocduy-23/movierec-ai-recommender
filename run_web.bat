@echo off
setlocal
cd /d "%~dp0"
set "PY=python"
if exist ".venv\Scripts\python.exe" set "PY=.venv\Scripts\python.exe"
if not exist "frontend\node_modules\vite" (
  echo Hay cai giao dien bang npm --prefix frontend ci
  exit /b 1
)
"%PY%" -c "import uvicorn" || exit /b 1
start "MovieRec Backend" "%PY%" -m uvicorn app.main:app --app-dir backend --host 127.0.0.1 --port 8000
start "MovieRec Frontend" /D "%CD%\frontend" npm.cmd run dev -- --host 127.0.0.1 --port 5173 --strictPort --open
endlocal
