# STATE.md — خلاصه کل کار (اول این را بخوان، آخر هر کار به‌روز کن)

## هدف
ادغام هسته [Instagram-Reel-Automation] (پوشه `reelforge/`، استودیوی زنده) با ۹ ابزار IG Studio (پوشه `igstudio/`) در یک ریپو.

## وضعیت واقعی ریپو (آخرین بررسی: 2026-12-18)
- شاخه `main` فقط ۳ کامیت baseline دارد: هسته دست‌نخورده + فایل‌های ابزار + requirements/.gitignore ادغام‌شده.
- کامیت ادغام (`c47e57a`: bridge، api_publish، QC، alerts، تب Page، تغییر نام، STATE.md) فقط داخل sandbox قبلی ساخته شد، پوشش خطا داد و **هرگز در گیت نرسید**؛ با ریست sandbox از بین رفته.
- یعنی هنوز انجام‌نشده: `reelforge/bridge.py`، `stages/api_publish.py`، endpointهای `/api/page|rules|calendar` در server.py، تب Page در UI، تغییر `data/`→`pages/` در ابزار، لوگوی اینستاگرام، تغییر نام ReelForge→IG Studio.

## ساختار
- `reelforge/` هسته (FastAPI + orchestrator + stages: trends, script, critic, video, metadata, upload)
- `igstudio/` ابزارها (monitor, policies, ideas, captions, qc, approve, publish, metrics, analyze, dashboard, alerts, refresh)
- `config/pages.yaml`, `rules/`, `queue/`, `inbox/`, `.github/workflows/`, `docs/`

## قواعد کار
1. اول STATE.md بخوان. 2. ادیت‌ها را انجام بده و در گیت push کن. 3. STATE.md را به‌روز کن. 4. چیزی در memory ذخیره نشود. 5. تأیید دوباره نگیر.
6. هیچ توکنی در فایل یا گیت نوشته نشود.

## کار بعدی
- بازسازی ادغام (bridge، api_publish، endpointها، تب Page، rename، مسیر pages/) و تست `python -m unittest discover -s tests`.
