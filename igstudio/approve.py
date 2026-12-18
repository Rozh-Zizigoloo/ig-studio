from .common import queue_items, save_item

def run(pid, item_id, decision, publish_at=""):
    it = next((i for i in queue_items(pid) if i["id"] == item_id), None)
    if not it:
        raise SystemExit("item not found")
    if decision == "approve" and it["status"] not in ("draft", "failed", "rejected"):
        raise SystemExit(f"cannot approve item in status {it['status']}")
    if it["status"] == "published":
        raise SystemExit("already published")
    it["status"] = "approved" if decision == "approve" else "rejected"
    if publish_at:
        from datetime import datetime
        if datetime.fromisoformat(publish_at).tzinfo is None:
            raise SystemExit("publish_at needs an offset, e.g. 2027-01-05T18:00+03:30")
        it["publish_at"] = publish_at
    save_item(pid, it)
