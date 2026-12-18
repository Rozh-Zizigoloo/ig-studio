"""ابزار ۱: مانیتور پیج."""
from .common import now, write
from .ig import IG

def run(pid):
    ig = IG(pid)
    profile = ig.profile()
    write(f"pages/{pid}/profile.json", profile)
    write(f"pages/{pid}/posts.json", ig.media())
    history = f"{now():%Y-%m-%d},{profile.get('followers_count', 0)},{profile.get('media_count', 0)}\n"
    from .common import ROOT
    f = ROOT / f"pages/{pid}/followers.csv"
    old = f.read_text() if f.exists() else "date,followers,media\n"
    old = "".join(l for l in old.splitlines(True) if not l.startswith(history[:10]))
    f.write_text(old + history)
