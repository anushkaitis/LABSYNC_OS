import subprocess,shutil
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent;SCRIPT=ROOT/'bash/system_monitor.sh'
def display_system_info():
 candidates=[shutil.which('bash'),r'C:\Program Files\Git\bin\bash.exe',r'C:\Program Files\Git\usr\bin\bash.exe'];bash=next((p for p in candidates if p and Path(p).exists()),None)
 if not bash:print('Bash unavailable; install Git for Windows.');return
 try:r=subprocess.run([bash,str(SCRIPT)],cwd=ROOT,capture_output=True,text=True,timeout=15);print(r.stdout);print(r.stderr if r.stderr else '')
 except Exception as e:print('Monitoring error:',e)
