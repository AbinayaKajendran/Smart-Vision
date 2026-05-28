import sys, os, subprocess

# Set PATH with System32
env = os.environ.copy()
env['PATH'] = env.get('SystemRoot', 'C:\\Windows') + '\\System32;' + env.get('PATH', '')
env['PYTHONPATH'] = 'C:\\Users\\abika\\Downloads\\smart_vision_full'

r = subprocess.run(
    [sys.executable, '-c', "from modules import SmartVisionPro; print('OK')"],
    env=env,
    capture_output=True,
    text=True,
    cwd='C:\\Users\\abika\\Downloads\\smart_vision_full'
)
print('RC:', r.returncode)
print('OUT:', r.stdout.strip())
print('ERR:', r.stderr[:200] if r.stderr else '')
