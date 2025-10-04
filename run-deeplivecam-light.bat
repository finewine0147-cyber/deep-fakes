@echo off
cd /d C:\Deep-Live-Cam
if exist models\GFPGANv1.4.pth rename models\GFPGANv1.4.pth GFPGANv1.4.pth.disabled
if exist models\inswapper_128_fp16.onnx rename models\inswapper_128_fp16.onnx inswapper_128_fp16.onnx.disabled
call venv\Scripts\activate.bat
REM Light launcher: conservative defaults. Adjust camera-index below.
python run.py --execution-threads 1 --frame-processor face_swapper --keep-audio --keep-fps --camera-index 0
echo Deep Live Cam (Light) exited. Press key to close.
pause >nul
