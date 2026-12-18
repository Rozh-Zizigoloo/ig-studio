import argparse, sys, traceback
from . import monitor, policies, ideas, captions, approve, publish, metrics, analyze, dashboard, refresh, alerts
from .common import pages

PER_PAGE = {"monitor": monitor, "ideas": ideas, "prepare": captions, "publish": publish,
            "metrics": metrics, "analyze": analyze}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("command", choices=[*PER_PAGE, "policies", "dashboard", "refresh", "approve"])
    ap.add_argument("--page")
    ap.add_argument("--item")
    ap.add_argument("--decision", choices=["approve", "reject"])
    ap.add_argument("--publish-at", default="")
    a = ap.parse_args()
    failed = False
    if a.command == "policies": policies.run()
    elif a.command == "dashboard": dashboard.run()
    elif a.command == "refresh": refresh.run()
    elif a.command == "approve": approve.run(a.page, a.item, a.decision, a.publish_at)
    else:
        for p in pages():
            if a.page and p["id"] != a.page:
                continue
            try:
                PER_PAGE[a.command].run(p["id"])
            except Exception as e:
                traceback.print_exc()
                alerts.send(f"{p['id']}: خطا در {a.command}: {str(e)[:200]}")
                failed = True
    sys.exit(1 if failed else 0)

if __name__ == "__main__":
    main()
