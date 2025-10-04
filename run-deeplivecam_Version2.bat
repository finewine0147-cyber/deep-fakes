@echo off
REM Start Deep-Live-Cam from its repo and venv
cd /d C:\Deep-Live-Cam
call C:\Deep-Live-Cam\venv\Scripts\activate.bat
REM Use fewer threads for your 4GB GPU if needed; start with 1 or 2 to test performance
python run.py --execution-provider cuda --execution-threads 1
echo.
echo Deep-Live-Cam exited. Press any key to close.
pause >nul