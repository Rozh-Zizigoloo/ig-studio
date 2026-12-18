"""ابزار ۹: چک‌لیست در README."""
from .common import pages, now, read_json, read_text, queue_items, write

START, END = "<!-- DASHBOARD:START -->", "<!-- DASHBOARD:END -->"

def build():
    out = [f"آخرین به‌روزرسانی: {now():%Y-%m-%d %H:%M} UTC"]
    for p in pages():
        pid = p["id"]
        q = {i["id"]: i for i in queue_items(pid)}
        plan = read_json(f"pages/{pid}/calendar.json", {"items": []})["items"]
        out.append(f"\n### پیج `{pid}`")
        for label, path in [("داده پیج", "profile.json"), ("تقویم و پرامپت", "ideas.md"),
                            ("شیت آمار", "posts_summary.csv"), ("گزارش رشد", "report.md")]:
            exists = bool(read_text(f"pages/{pid}/{path}"))
            out.append(f"- [{'x' if exists else ' '}] " + (f"[{label}](pages/{pid}/{path})" if exists else label))
        done = [i for i in q.values() if i["status"] == "published"]
        out.append(f"\n**انجام‌شده ({len(done)})**")
        out += [f"- [x] `{i['id']}`" for i in done[-15:]]
        out.append("\n**پیش رو**")
        for i in plan:
            st = q.get(i["id"], {}).get("status", "منتظر فایل")
            if st not in ("published", "rejected") and (i["id"] in q or i["date"] >= f"{now():%Y-%m-%d}"):
                out.append(f"- [ ] {i['date']} {i['time']} · `{i['id']}` · {i['topic']} · **{st}**")
    return "\n".join(out)

def run():
    text = read_text("README.md")
    head, rest = text.split(START)
    write("README.md", f"{head}{START}\n{build()}\n{END}{rest.split(END)[1]}")
