import csv, json, os, subprocess
from datetime import datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo
import yaml

ROOT = Path(os.environ.get("IGS_ROOT", Path(__file__).resolve().parents[1]))

def pages():
    return yaml.safe_load((ROOT / "config/pages.yaml").read_text(encoding="utf-8"))["pages"]

def page(pid):
    return next(p for p in pages() if p["id"] == pid)

def now():
    return datetime.now(timezone.utc)

def local_iso(date, time, tz):
    return datetime.fromisoformat(f"{date}T{time}").replace(tzinfo=ZoneInfo(tz)).isoformat()

def read_json(path, default=None):
    p = ROOT / path
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else default

def read_text(path, default=""):
    p = ROOT / path
    return p.read_text(encoding="utf-8") if p.exists() else default

def write(path, content):
    p = ROOT / path
    p.parent.mkdir(parents=True, exist_ok=True)
    if not isinstance(content, str):
        content = json.dumps(content, ensure_ascii=False, indent=2)
    p.write_text(content, encoding="utf-8")

def read_csv(path):
    p = ROOT / path
    if not p.exists():
        return []
    with p.open(encoding="utf-8") as f:
        return list(csv.DictReader(f))

def write_csv(path, rows, fields):
    p = ROOT / path
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)

def queue_items(pid):
    d = ROOT / "queue" / pid
    return [json.loads(f.read_text(encoding="utf-8")) for f in sorted(d.glob("*.json"))] if d.exists() else []

def save_item(pid, item):
    write(f"queue/{pid}/{item['id']}.json", item)

def commit(message):
    """ذخیره وضعیت در گیت (فقط داخل GitHub Actions)."""
    if os.environ.get("GITHUB_ACTIONS") == "true":
        subprocess.run(["bash", str(ROOT / "scripts_commit.sh"), message], check=True, cwd=ROOT)
