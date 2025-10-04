"""
A small smoke test that imports core modules and reports success/failure per package.
Run this with the same Python environment you plan to run the app in.
"""
import importlib
import sys

modules_to_check = [
    'cv2',
    'numpy',
    'torch',
    'onnxruntime',
    'insightface',
    'tensorflow',
    'customtkinter',
    'PIL',
]

print('Running smoke import test...')
errors = []
for name in modules_to_check:
    try:
        importlib.import_module(name)
        print(f'OK: {name}')
    except Exception as e:
        print(f'FAIL: {name} -> {e.__class__.__name__}: {e}')
        errors.append((name, str(e)))

# Try importing project modules
project_imports = ['modules.core', 'modules.ui', 'modules.face_analyser']
for name in project_imports:
    try:
        importlib.import_module(name)
        print(f'OK: {name}')
    except Exception as e:
        print(f'FAIL: {name} -> {e.__class__.__name__}: {e}')
        errors.append((name, str(e)))

if errors:
    print('\nSummary: Detected import issues. Install missing dependencies listed above (pip install -r requirements.txt).')
    sys.exit(2)
else:
    print('\nSummary: All imports successful.')
    sys.exit(0)
