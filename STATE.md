# STATE.md — خلاصه کل کار (اول این را بخوان، آخر هر کار به‌روز کن)

## هدف
ادغام هسته [Instagram-Reel-Automation] (پوشه `reelforge/`، استودیوی زنده) با ۹ ابزار IG Studio (پوشه `igstudio/`) در یک ریپو.

## وضعیت (آخرین بررسی: 2026-12-18)
- انجام‌شده و در گیت: bridge، api_publish، QC، alerts، endpointهای `/api/page|rules|calendar`، مسیر `pages/`، تست‌ها OK (کامیت cdc2131).
- در این نوبت: طراحی فارسی/RTL «Aurora Ink» (`reelforge/static/theme.css`)، ترجمه کامل `index.html`، نماهای «پیج من» و «تقویم و ایده»، نمایش QC در صف تأیید، رنگ‌بندی `studio.html`.
- باگ رفع‌شده: `/static/theme.css` سرو نمی‌شد (مسیر صریح در server.py اضافه شد).

## ساختار
- `reelforge/` هسته (FastAPI + orchestrator + stages) · `igstudio/` ابزارها · `config/pages.yaml`, `rules/`, `pages/`, `queue/`, `inbox/`, `docs/`

## قواعد کار
1. اول STATE.md بخوان. 2. ادیت‌ها را انجام بده و push کن. 3. STATE.md را به‌روز کن. 4. چیزی در memory ذخیره نشود. 5. تأیید دوباره نگیر. 6. توکن هرگز در فایل/گیت نوشته نشود.

## کار بعدی
- ترجمه فارسی `studio.html` (متن‌ها)، لوگوی اینستاگرام، تست ظاهری در مرورگر.

## مقایسه با SAYYAdORG/ig-studio (2026-12-18)
- آن ریپو فقط پکیج ۹ ابزار (`igstudio/` + workflows + docs/MODELS.md) است؛ بدون استودیو، رابط وب، رندر ویدیو و ترند. مسیر داده‌اش `data/` است (ما `pages/`).
- ریپوی ما = همان ۹ ابزار + هسته `reelforge/` (ترند، اسکریپت، منتقد، رندر ۶۰fps، پنل فارسی، پل bridge، انتشار API، QC در خط تولید).
- فقط در آن: `docs/MODELS.md` (می‌شود منتقل کرد).

## README (2026-12-18)
- README.md بازنویسی شد: معرفی نرم‌افزار، ورک‌فلو، نصب (محلی و Actions)، دسترسی‌های لازم، Secrets، جدول ورودی/خروجی ابزارها، ویژگی‌ها، محدودیت‌ها، ساختار.
- کار بعدی: ترجمه studio.html، لوگو، تست ظاهری، انتقال docs/MODELS.md.

## وضعیت Flow Studio (2026-12-18، بررسی)
- ماژول `flowstudio/` (تحلیل پیج، پرامپت Flow، کپشن/هشتگ، شیت آمار، رودمپ) و `rules/algorithm.md` هنوز در گیت **نیستند**؛ فقط در نشست قبلی ساخته شده بودند و commit/push نشدند، پس README عمداً تغییر نکرد.
- کار بعدی: بازسازی و push ماژول `flowstudio/` (store, ai, analytics, collect, prompts, api)، اتصال router به `reelforge/server.py`، تب رابط وب، سپس به‌روزرسانی README.
