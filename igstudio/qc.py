"""پیشنهاد ب: کنترل کیفیت قبل از انتشار. واترمارک را خودتان هنگام تأیید ببینید."""
import json, re, subprocess
from pathlib import Path
from PIL import Image

def probe(path):
    path = Path(path)
    if path.suffix.lower() in (".jpg", ".jpeg"):
        with Image.open(path) as im:
            return {"width": im.width, "height": im.height, "seconds": 0}
    out = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-print_format", "json",
                     "-show_streams", "-show_format", str(path)]))
    v = next(s for s in out["streams"] if s["codec_type"] == "video")
    return {"width": v["width"], "height": v["height"], "seconds": float(out["format"]["duration"]),
            "audio": any(s["codec_type"] == "audio" for s in out["streams"])}

def check(kind, info, size_mb, caption=""):
    errors, warnings = [], []
    ratio = info["width"] / info["height"]
    if kind == "photo":
        if not 0.79 <= ratio <= 1.92: errors.append("نسبت تصویر باید بین 4:5 و 1.91:1 باشد")
        if size_mb > 8: errors.append("عکس بزرگ‌تر از ۸ مگابایت است")
    else:
        if abs(ratio - 9 / 16) > 0.03: warnings.append("نسبت ۹:۱۶ نیست")
        if size_mb > (100 if kind == "story" else 300): errors.append("حجم فایل زیاد است")
    if info["seconds"]:
        if kind == "reel" and not 3 <= info["seconds"] <= 180: errors.append("طول ریلز باید ۳ تا ۱۸۰ ثانیه باشد")
        if kind == "story" and not 3 <= info["seconds"] <= 60: errors.append("طول استوری باید ۳ تا ۶۰ ثانیه باشد")
        if not info.get("audio"): warnings.append("ویدیو صدا ندارد")
    if info["width"] < 720: warnings.append("عرض کمتر از ۷۲۰ پیکسل")
    if len(re.findall(r"#\w+", caption)) > 5: errors.append("بیش از ۵ هشتگ")
    if len(caption) > 2200: errors.append("کپشن بیش از ۲۲۰۰ نویسه")
    return errors, warnings
