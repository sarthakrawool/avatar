"""Read-only check of Mac hardware, tools and the local Shuttrr catalog."""
import json, os, platform, shutil, subprocess, sys
from pathlib import Path

if platform.system() != 'Darwin':
    sys.exit('Shuttrr needs an Apple silicon Mac. The script-writing skill works on any computer.')
if platform.machine() != 'arm64':
    sys.exit('Run in a native arm64 Terminal on Apple silicon.')
ram=int(subprocess.check_output(['sysctl','-n','hw.memsize']))/2**30
free=shutil.disk_usage(Path.home()).free/2**30
print(f'macOS {platform.mac_ver()[0]}, {ram:.0f} GiB unified memory, {free:.1f} GiB free on home volume')
for tool in ['ffmpeg','ffprobe']:
    print(tool, 'found' if shutil.which(tool) else 'missing')
binary=Path.home()/'.shutter/venv/bin/shutter'
if not binary.is_file():
    sys.exit('Complete the first launch of Shuttrr, then rerun the check.')
models=json.loads(subprocess.check_output([binary,'--json','catalog'],timeout=90))['models']
total=0
for key in ['longcat-avatar-1.6-8bit','fish-drama3-8bit']:
    item=next((m for m in models if m['id']==key),None)
    if not item:
        print(key, 'missing from catalog. Check for an update.')
        continue
    fit=item.get('fit') or {}
    size=(item.get('size_bytes') or 0)/2**30
    print(key, fit.get('label','check fit'), 'installed' if item.get('installed') else f'{size:.1f} GiB download')
    if item.get('fits_this_mac') is False or fit.get('level')=='no_fit':
        print('Skip this model.')
    elif not item.get('installed'):
        total+=size
print(f'Estimated additional weights for compatible models: {total:.1f} GiB. Reserve extra space for caches and output.')
if total>=free: print('Insufficient space. Do not start downloads.')
