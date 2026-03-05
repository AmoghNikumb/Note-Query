
import subprocess
import re

def get_installed():
    out = subprocess.check_output(['pip', 'list']).decode('utf-8')
    installed = {}
    for line in out.split('\n')[2:]:
        parts = re.split(r'\s+', line.strip())
        if len(parts) >= 2:
            installed[parts[0].lower()] = parts[1]
    return installed

def get_requirements(filepath):
    reqs = []
    with open(filepath, 'r') as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith('#'):
                parts = re.split(r'==|>=|<=|>|<', line)
                name = parts[0].strip().lower()
                version = parts[1].strip() if len(parts) > 1 else None
                reqs.append((name, version))
    return reqs

installed = get_installed()
requirements = get_requirements('requirements.txt')

missing = []
mismatch = []

for req_name, req_ver in requirements:
    if req_name not in installed:
        missing.append(req_name)
    elif req_ver and installed[req_name] != req_ver:
        mismatch.append((req_name, req_ver, installed[req_name]))

print(f"Total Requirements: {len(requirements)}")
print(f"Missing Packages: {len(missing)}")
if missing:
    print(", ".join(missing[:10]) + ("..." if len(missing) > 10 else ""))
print(f"Version Mismatches: {len(mismatch)}")
if mismatch:
    for m in mismatch[:5]:
        print(f"  {m[0]}: expected {m[1]}, found {m[2]}")
