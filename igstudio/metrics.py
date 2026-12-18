"""ابزار ۷: آمار هر پست و استوری."""
from .common import now, read_csv, write_csv
from .ig import IG, IGError
from . import alerts

FIELDS = ["checked_at", "media_id", "type", "posted_at", "permalink", "views", "reach", "likes",
          "comments", "shares", "saved", "replies", "avg_watch_ms"]
FEED = ["views", "reach", "likes", "comments", "shares", "saved"]

def run(pid):
    ig = IG(pid)
    rows = read_csv(f"pages/{pid}/metrics.csv")
    previous = {r["media_id"]: r for r in rows}
    items = [(m, m.get("media_product_type", "FEED")) for m in ig.media()]
    items += [(s, "STORY") for s in ig.stories()]
    for m, kind in items:
        wanted = ["views", "reach", "shares", "replies"] if kind == "STORY" else \
                 FEED + (["ig_reels_avg_watch_time"] if kind == "REELS" else [])
        try:
            v = ig.insights(m["id"], wanted)
        except IGError as e:
            print("insights skipped", m["id"], e)
            continue
        row = {"checked_at": now().isoformat(timespec="minutes"), "media_id": m["id"], "type": kind,
               "posted_at": m.get("timestamp", ""), "permalink": m.get("permalink", ""),
               "avg_watch_ms": v.pop("ig_reels_avg_watch_time", ""), **v}
        old = previous.get(m["id"])
        if old and int(old.get("views") or 0) >= 100 and int(row.get("views") or 0) >= 3 * int(old["views"]):
            alerts.send(f"{pid}: رشد غیرعادی {row['permalink']} ({old['views']} → {row['views']})")
        rows.append(row)
    write_csv(f"pages/{pid}/metrics.csv", rows, FIELDS)          # تاریخچه
    latest = {r["media_id"]: r for r in rows}
    write_csv(f"pages/{pid}/posts_summary.csv", latest.values(), FIELDS)  # شیت کلی، یک ردیف برای هر پست
