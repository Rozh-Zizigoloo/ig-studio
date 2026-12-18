import os, shutil, tempfile, unittest
from pathlib import Path
from unittest import mock

SRC = Path(__file__).resolve().parents[1]
TMP = Path(tempfile.mkdtemp())
os.environ["IGS_ROOT"] = str(TMP)
os.environ.pop("GITHUB_ACTIONS", None)
os.environ.pop("TELEGRAM_BOT_TOKEN", None)
shutil.copytree(SRC / "config", TMP / "config")
shutil.copy(SRC / "README.md", TMP / "README.md")

from PIL import Image
from igstudio import ideas, captions, approve, publish, metrics, dashboard, common, qc

class FakeIG:
    published = []
    def __init__(self, pid): pass
    def publish(self, *a): self.published.append(a); return "m1"
    def media(self): return [{"id": "m1", "media_product_type": "FEED"}]
    def stories(self): return []
    def insights(self, mid, names): return {n: 5 for n in names}

class Flow(unittest.TestCase):
    def test_loop(self):
        plan = {"niche": "n", "audience": "a", "frequency_reason": "f", "items": [
            {"id": "tea", "date": "2020-01-01", "time": "10:00", "kind": "photo", "topic": "t",
             "hook": "h", "prompt": "p", "aspect": "4:5"}]}
        with mock.patch("igstudio.llm.ask_json", return_value=plan):
            ideas.run("main")
        (TMP / "inbox/main").mkdir(parents=True)
        Image.new("RGB", (1080, 1350)).save(TMP / "inbox/main/2020-01-01-tea.jpg")
        with mock.patch("igstudio.llm.ask_json", return_value={"caption": "سلام #a"}):
            captions.run("main")
        with mock.patch.object(publish, "IG", FakeIG), mock.patch.object(publish, "media_url", return_value="u.jpg"):
            publish.run("main")
            self.assertEqual(FakeIG.published, [])            # بدون تأیید منتشر نمی‌شود
            approve.run("main", "2020-01-01-tea", "approve")
            publish.run("main"); publish.run("main")
            self.assertEqual(len(FakeIG.published), 1)        # فقط یک بار
        with mock.patch.object(metrics, "IG", FakeIG):
            metrics.run("main")
        dashboard.run()
        self.assertIn("2020-01-01-tea", (TMP / "README.md").read_text(encoding="utf-8"))
        self.assertEqual(common.read_csv("pages/main/posts_summary.csv")[0]["views"], "5")

    def test_qc(self):
        errors, _ = qc.check("reel", {"width": 1080, "height": 1920, "seconds": 200}, 5, "#a #b #c #d #e #f")
        self.assertEqual(len(errors), 2)
