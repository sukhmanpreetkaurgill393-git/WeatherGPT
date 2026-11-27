@echo off
setlocal
cd /d "%~dp0"
echo ==============================================
echo          WeatherGPT - Windows Launcher
echo ==============================================
where py >nul 2>nul
if errorlevel 1 (
  where python >nul 2>nul
  if errorlevel 1 (
    echo Python was not found. Install Python 3.10 or newer from python.org.
    pause
    exit /b 1
  )
  set PYTHON=python
) else (
  set PYTHON=py
)
if not exist ".venv\Scripts\python.exe" (
  echo Creating virtual environment...
  %PYTHON% -m venv .venv
  if errorlevel 1 goto fail
)
call ".venv\Scripts\activate.bat"
echo Installing or checking required packages...
python -m pip install --upgrade pip
if errorlevel 1 goto fail
python -m pip install -r requirements.txt
if errorlevel 1 goto fail
echo Starting WeatherGPT at http://localhost:8501
python -m streamlit run app.py
if errorlevel 1 goto fail
exit /b 0
:fail
echo.
echo Setup or launch failed. Check the error above and your internet connection.
pause
exit /b 1
