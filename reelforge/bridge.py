"""پل بین هسته‌ی استودیو و ابزارهای IG Studio: قوانین، آمار پیج، کنترل کیفیت، هشدار."""
from __future__ import annotations

import os
import time
from pathlib import Path

from . import config

_snap: dict = {"t": 0, "data": None}


def page_id() -> str:
    return (config.load().get("ig") or {}).get("page", "main")


def s3_ready() -> bool:
    return all(os.environ.get(k) for k in ("S3_ENDPOINT", "S3_ACCESS_KEY", "S3_SECRET_KEY", "S3_BUCKET"))


def api_ready() -> bool:
    return bool(os.environ.get("IG_ACCOUNTS"))


def _read(rel: str) -> str:
    p = config.ROOT / rel
    return p.read_text(encoding="utf-8") if p.exists() else ""


def rules_suffix() -> str:
    """قوانین اینستاگرام (rules/*.md) به انتهای هر پرامپت سیستم اضافه می‌شود."""
    d = config.ROOT / "rules"
    if not d.exists():
        return ""
    txt = "\n\n".join(f.read_text(encoding="utf-8") for f in sorted(d.glob("*.md")))
    pid = page_id()
    lessons = _read(f"pages/{pid}/lessons.md")
    out = "\n\n# Instagram rules (must follow)\n" + txt[:6000]
    if lessons:
        out += "\n\n# Lessons from this page's real results\n" + lessons[:3000]
    return out


def page_snapshot(force: bool = False) -> dict:
    """پروفایل پیج و تاریخچه‌ی فالوور (کش ۱۰ دقیقه‌ای؛ بدون توکن از فایل‌های ذخیره‌شده)."""
    if not force and _snap["data"] and time.time() - _snap["t"] < 600:
        return _snap["data"]
    pid = page_id()
    profile, live = None, False
    if api_ready():
        try:
            from igstudio.ig import IG
            profile, live = IG(pid).profile(), True
        except Exception as e:  # noqa: BLE001
            profile = {"error": str(e)[:200]}
    if profile is None or "error" in (profile or {}):
        import json
        try:
            saved = json.loads(_read(f"pages/{pid}/profile.json") or "null")
        except ValueError:
            saved = None
        profile = saved or profile or {}
    followers = []
    for line in _read(f"pages/{pid}/followers.csv").splitlines()[1:]:
        parts = line.split(",")
        if len(parts) >= 2 and parts[1].isdigit():
            followers.append({"date": parts[0], "followers": int(parts[1])})
    data = {"profile": profile, "followers": followers[-60:], "live": live, "connected": api_ready()}
    _snap.update(t=time.time(), data=data)
    return data


def qc_check(video_path: str, caption: str) -> dict:
    """ابزار ۵: کنترل کیفیت قبل از انتشار. خطا در ابزار QC هرگز اجرا را خراب نمی‌کند."""
    try:
        from igstudio import qc
        p = Path(video_path)
        info = qc.probe(p)
        errors, warnings = qc.check("reel", info, p.stat().st_size / 1e6, caption)
        return {"ok": not errors, "errors": errors, "warnings": warnings, "info": info}
    except Exception as e:  # noqa: BLE001  (مثلاً ffprobe نصب نیست)
        return {"ok": True, "errors": [], "warnings": [f"QC اجرا نشد: {type(e).__name__}"], "info": {}}


def alert(text: str) -> None:
    try:
        from igstudio import alerts
        alerts.send(text)
    except Exception:  # noqa: BLE001
        pass
