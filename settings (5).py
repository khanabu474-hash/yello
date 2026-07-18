"""
Creates a .pth file so Python finds the app root (where settings.py lives).
Railway places code at /app — this ensures all imports work correctly.
"""
import site, os, sys

# In Railway, code is at /app. Add it to sys.path so 'import settings' works.
app_dir = os.path.dirname(os.path.abspath(__file__))
if app_dir not in sys.path:
    sys.path.insert(0, app_dir)

# Also write a .pth file into site-packages so gunicorn workers inherit it
venv_bases = [
    os.environ.get('VIRTUAL_ENV', ''),
    '/app/.venv',
    os.path.expanduser('~/.venv'),
]
for venv_path in venv_bases:
    if not venv_path or not os.path.exists(venv_path):
        continue
    for py_ver in ['python3.13', 'python3.12', 'python3.11', 'python3.10']:
        site_pkgs = f'{venv_path}/lib/{py_ver}/site-packages'
        if os.path.exists(site_pkgs):
            pth_file = f'{site_pkgs}/lamlibaas.pth'
            with open(pth_file, 'w') as f:
                f.write(app_dir + '\n')
            print(f'✓ Created {pth_file} → {app_dir}')
            break
    break
else:
    # Fallback: just confirm sys.path (Railway nixpacks handles it)
    print(f'✓ sys.path includes {app_dir}')
