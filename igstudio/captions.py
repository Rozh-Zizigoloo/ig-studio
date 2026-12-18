"""ابزار ۴ (دریافت رسانه) و ۵ (کپشن و لینک)."""
from .common import ROOT, read_json, queue_items, save_item, page
from .policies import all_rules
from . import llm, qc, alerts

def caption_for(cfg, it):
    r = llm.ask_json("Write Instagram captions in the page language following the rules. At most 5 hashtags. "
                     "Links in captions are not clickable: refer to the bio link only when relevant. Do not invent facts or URLs.",
                     f"Language: {cfg['language']}\nPost: {it}\nRules:\n{all_rules()}\n"
                     'Schema: {"caption":"including hashtags","link_note":""}')
    return r["caption"], r.get("link_note", "")

def run(pid):
    cfg = page(pid)
    plan = {i["id"]: i for i in read_json(f"pages/{pid}/calendar.json", {"items": []})["items"]}
    done = {i["id"]: i for i in queue_items(pid)}
    for f in sorted((ROOT / "inbox" / pid).glob("*")):
        if f.suffix.lower() not in (".mp4", ".jpg", ".jpeg"):
            continue
        prev = done.get(f.stem)
        if prev and prev["status"] != "qc_failed":
            continue
        it = plan.get(f.stem)
        if not it:
            alerts.send(f"{pid}: فایل {f.name} در تقویم نیست (نام فایل را بررسی کنید)")
            continue
        caption, note = ("", "") if it["kind"] == "story" else caption_for(cfg, it)
        errors, warnings = qc.check(it["kind"], qc.probe(f), f.stat().st_size / 1e6, caption)
        status = "qc_failed" if errors else "draft"
        save_item(pid, {"id": it["id"], "kind": it["kind"], "file": f.relative_to(ROOT).as_posix(),
                        "caption": caption, "link_note": note, "publish_at": it["publish_at"], "status": status,
                        "manual": bool(it.get("manual_story")), "ai_generated": True,
                        "errors": errors, "warnings": warnings})
        alerts.send(f"{pid}: {it['id']} → " + ("رد شد در کنترل کیفیت: " + "، ".join(errors) if errors else "منتظر تأیید شما"))
