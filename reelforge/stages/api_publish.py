"""انتشار با API رسمی اینستاگرام (بدون مرورگر): آپلود در S3/R2 و ساخت ریلز."""
from __future__ import annotations

import os

from .. import bridge


class ApiPublishError(RuntimeError):
    pass


def upload(ctx, video_path: str, caption: str) -> dict:
    if not bridge.api_ready():
        raise ApiPublishError("IG_ACCOUNTS تنظیم نشده است")
    if not bridge.s3_ready():
        raise ApiPublishError("S3_ENDPOINT / S3_ACCESS_KEY / S3_SECRET_KEY / S3_BUCKET تنظیم نشده است")
    from igstudio.ig import IG
    from igstudio.publish import media_url

    pid = bridge.page_id()
    ctx.step("Upload to storage", "running", "temporary private link")
    url = media_url(os.path.relpath(video_path, str(bridge.config.ROOT)))
    ctx.step("Upload to storage", "done")
    ctx.step("Instagram API", "running", "creating reel container")
    media_id = IG(pid).publish("reel", url, caption, True)
    ctx.step("Instagram API", "done", f"media {media_id}")
    return {"published": True, "media_id": media_id, "method": "api"}
