@echo off
REM Adjust path below if your repo is in a different folder
cd /d C:\Deep-Live-Cam
REM Activate the virtual environment
call C:\Deep-Live-Cam\venv\Scripts\activate.bat
REM Run Deep-Live-Cam (GPU provider). Adjust flags as desired.
python run.py --execution-provider cuda --execution-threads 3
REM Keep window open after exit so you can see errors/logs
echo.
echo Deep-Live-Cam exited. Press any key to close.
pause >nul