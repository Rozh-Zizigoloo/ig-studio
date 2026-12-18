"""تمدید توکن ۶۰ روزه و نوشتن آن در Secrets (هیچ توکنی در ریپو ذخیره نمی‌شود)."""
import json, os, subprocess
import requests
from .ig import accounts
from . import alerts

def run():
    acc = accounts()
    for pid, a in acc.items():
        r = requests.get("https://graph.instagram.com/refresh_access_token", timeout=60,
                         params={"grant_type": "ig_refresh_token", "access_token": a["token"]})
        if r.ok:
            a["token"] = r.json()["access_token"]
            print(f"::add-mask::{a['token']}")
        else:
            alerts.send(f"{pid}: تمدید توکن ناموفق؛ قبل از انقضا توکن تازه بسازید")
    if not os.environ.get("GH_TOKEN"):
        alerts.send("GH_SECRETS_PAT تنظیم نشده؛ توکن تمدیدشده ذخیره نشد")
        return
    subprocess.run(["gh", "secret", "set", "IG_ACCOUNTS"], input=json.dumps(acc), text=True, check=True)
