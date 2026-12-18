"""ابزار ۶: انتشار موارد تأییدشده‌ای که وقتشان رسیده."""
import os
from datetime import datetime
from .common import ROOT, now, queue_items, save_item, commit
from .ig import IG
from . import alerts

def media_url(path):
    """آپلود در فضای خصوصی R2/S3 و ساخت لینک موقت یک‌ساعته."""
    import boto3
    s3 = boto3.client("s3", endpoint_url=os.environ["S3_ENDPOINT"], region_name="auto",
                      aws_access_key_id=os.environ["S3_ACCESS_KEY"],
                      aws_secret_access_key=os.environ["S3_SECRET_KEY"])
    bucket = os.environ["S3_BUCKET"]
    s3.upload_file(str(ROOT / path), bucket, path)
    return s3.generate_presigned_url("get_object", Params={"Bucket": bucket, "Key": path}, ExpiresIn=3600)

def run(pid):
    for it in queue_items(pid):
        if it["status"] == "publishing":
            alerts.send(f"{pid}: وضعیت {it['id']} نامشخص است؛ در اینستاگرام بررسی کنید (دوباره منتشر نمی‌شود)")
            continue
        if it["status"] != "approved" or datetime.fromisoformat(it["publish_at"]) > now():
            continue
        if it.get("manual"):
            it["status"] = "manual"
            alerts.send(f"{pid}: استوری {it['id']} را دستی منتشر کنید: {it['file']}")
            save_item(pid, it)
            continue
        try:
            url = media_url(it["file"])
            it["status"] = "publishing"
            save_item(pid, it)
            commit(f"publishing {it['id']}")   # ثبت قبل از انتشار تا دو بار پست نشود
            it["media_id"] = IG(pid).publish(it["kind"], url, it["caption"], it.get("ai_generated", True))
            it["status"], it["published_at"] = "published", now().isoformat()
        except Exception as e:
            it["status"], it["errors"] = "failed", [str(e)[:300]]
            alerts.send(f"{pid}: انتشار {it['id']} ناموفق: {str(e)[:200]}")
        save_item(pid, it)
        commit(f"{it['status']} {it['id']}")
