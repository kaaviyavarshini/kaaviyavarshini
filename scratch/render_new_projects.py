import subprocess
import os

edge_path = r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'

tasks = [
    (
        r'file:///c:/Users/HEMA/kaaviyavarshini/scratch/yara_dashboard.html',
        r'c:\Users\HEMA\kaaviyavarshini\assets\project-yara.png'
    ),
    (
        r'file:///c:/Users/HEMA/kaaviyavarshini/scratch/nexus_solo_dashboard.html',
        r'c:\Users\HEMA\kaaviyavarshini\assets\project-nexus-solo.png'
    ),
    (
        r'file:///c:/Users/HEMA/kaaviyavarshini/scratch/sentinel_dashboard.html',
        r'c:\Users\HEMA\kaaviyavarshini\assets\project-sentinel.png'
    ),
]

for url, out_path in tasks:
    cmd = [
        edge_path,
        '--headless=new',
        '--disable-gpu',
        '--no-sandbox',
        '--window-size=1400,900',
        '--virtual-time-budget=2000',
        f'--screenshot={out_path}',
        url
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if os.path.exists(out_path):
        print(f"SUCCESS: {os.path.basename(out_path)} ({os.path.getsize(out_path)} bytes)")
    else:
        print(f"FAILED {os.path.basename(out_path)}: {res.stderr}")
