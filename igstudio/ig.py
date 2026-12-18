"""کلاینت رسمی Instagram API with Instagram Login."""
import json, os, time
import requests

BASE = "https://graph.instagram.com"
VER = os.environ.get("IG_API_VERSION", "v25.0")

class IGError(RuntimeError):
    pass

def accounts():
    return json.loads(os.environ["IG_ACCOUNTS"])

class IG:
    def __init__(self, pid):
        a = accounts()[pid]
        self.token, self.uid = a["token"], a["user_id"]

    def call(self, method, path, **params):
        r = requests.request(method, f"{BASE}/{VER}/{path}", timeout=60,
                             headers={"Authorization": f"Bearer {self.token}"},
                             params=params if method == "GET" else None,
                             data=params if method != "GET" else None)
        body = r.json()
        if r.status_code >= 400 or "error" in body:
            raise IGError(f"{path}: {body.get('error', {}).get('message', r.status_code)}")
        return body

    def profile(self):
        return self.call("GET", "me", fields="user_id,username,name,biography,followers_count,follows_count,media_count")

    def media(self, limit=50):
        return self.call("GET", f"{self.uid}/media", limit=limit,
                         fields="id,caption,media_type,media_product_type,permalink,timestamp,like_count,comments_count")["data"]

    def stories(self):
        return self.call("GET", f"{self.uid}/stories", fields="id,media_type,timestamp,permalink")["data"]

    def insights(self, media_id, metrics):
        data = self.call("GET", f"{media_id}/insights", metric=",".join(metrics))["data"]
        return {d["name"]: (d.get("values") or [d.get("total_value", {})])[0].get("value", 0) for d in data}

    def publish(self, kind, url, caption="", is_ai=True, wait=10):
        p = {"is_ai_generated": "true" if is_ai else "false"}
        is_video = url.split("?")[0].lower().endswith((".mp4", ".mov"))
        p["video_url" if is_video else "image_url"] = url
        if kind == "reel":
            p.update(media_type="REELS", caption=caption)
        elif kind == "story":
            p["media_type"] = "STORIES"
        else:
            p["caption"] = caption
        cid = self.call("POST", f"{self.uid}/media", **p)["id"]
        for _ in range(60):
            status = self.call("GET", cid, fields="status_code")["status_code"]
            if status == "FINISHED":
                return self.call("POST", f"{self.uid}/media_publish", creation_id=cid)["id"]
            if status in ("ERROR", "EXPIRED"):
                raise IGError(f"container {status}")
            time.sleep(wait)
        raise IGError("container timeout")
