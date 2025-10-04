"""Quick environment diagnostics for Deep-Live-Cam venv.
Run this inside your project's venv to collect GPU/provider info.
"""
import sys
import platform
import os

print('Python executable:', sys.executable)
print('Platform:', platform.platform())

# PATH snippet
print('\nPATH (truncated):')
path = os.environ.get('PATH', '')
for p in path.split(os.pathsep)[:10]:
    print('  ', p)

try:
    import torch
    print('\nTorch version:', torch.__version__)
    print('Torch CUDA available:', torch.cuda.is_available())
    try:
        print('CUDA device count:', torch.cuda.device_count())
        if torch.cuda.device_count() > 0:
            print('Current device name:', torch.cuda.get_device_name(0))
    except Exception as e:
        print('Torch CUDA query failed:', e)
except Exception as e:
    print('\nTorch not available:', e)

try:
    import onnxruntime as ort
    print('\nonnxruntime version:', ort.__version__)
    try:
        providers = ort.get_available_providers()
        print('onnxruntime providers:', providers)
    except Exception as e:
        print('Error querying onnxruntime providers:', e)
except Exception as e:
    print('\nonnxruntime not available:', e)

try:
    import subprocess
    res = subprocess.run(['nvidia-smi', '-L'], capture_output=True, text=True)
    print('\nnvidia-smi -L output:')
    print(res.stdout or res.stderr)
except Exception as e:
    print('\nCould not run nvidia-smi:', e)

print('\nEnvironment summary complete.')
