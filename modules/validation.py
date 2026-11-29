import json, subprocess, shutil
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
def ensure_dirs():
    for d in ('results/charts','results/reports','results/logs'): (ROOT/d).mkdir(parents=True,exist_ok=True)
def load_json(rel,default=None):
    try:
        with (ROOT/rel).open(encoding='utf-8') as f:return json.load(f)
    except (OSError,json.JSONDecodeError) as e: print(f'Dataset read error: {e}');return default
def log_activity(msg):
    ensure_dirs(); path=ROOT/'results/logs/activity.log'
    from datetime import datetime
    with path.open('a',encoding='utf-8') as f:f.write(f'[{datetime.now():%Y-%m-%d %H:%M:%S}] {msg}\n')
    bash=shutil.which('bash'); script=ROOT/'bash/activity_logger.sh'
    if bash and script.exists():
        try:subprocess.run([bash,str(script),msg],cwd=ROOT,timeout=5,capture_output=True)
        except Exception:pass
