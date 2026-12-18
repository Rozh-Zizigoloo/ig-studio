# راه‌اندازی
**هیچ توکنی را در چت، فایل یا دستورالعمل پروژه نگذارید. فقط GitHub Secrets.**

1. ریپوی **خصوصی** بسازید و فایل‌ها را push کنید.
2. Settings → Actions → General → Workflow permissions → **Read and write**.
3. اینستاگرام را Business کنید. در developers.facebook.com اپ بسازید، «Instagram API with Instagram Login» را اضافه کنید، پیج خودتان را وصل کنید و توکن بلندمدت بسازید. مجوزها: `instagram_business_basic`, `instagram_business_content_publish`, `instagram_business_manage_insights`.
4. Settings → Secrets and variables → Actions:

| Secret | مقدار |
|---|---|
| `IG_ACCOUNTS` | `{"main":{"token":"...","user_id":"..."}}` |
| `ANTHROPIC_API_KEY` | کلید API (هزینه جدا دارد) |
| `S3_ENDPOINT`, `S3_ACCESS_KEY`, `S3_SECRET_KEY`, `S3_BUCKET` | Cloudflare R2 (باکت خصوصی) |
| `TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID` | هشدارها؛ ربات را با @BotFather بسازید |
| `GH_SECRETS_PAT` | توکن fine-grained فقط برای همین ریپو با دسترسی Secrets: Read and write |

5. Actions → **weekly** → Run workflow.

## افزودن پیج دیگر
یک بخش در `config/pages.yaml` و یک کلید هم‌نام در `IG_ACCOUNTS` اضافه کنید.

## نکته‌ها
- زمان‌بندی GitHub ممکن است چند دقیقه تا بیشتر تأخیر داشته باشد.
- اجرای هر ۳۰ دقیقه در ریپوی خصوصی سهمیه دقیقه Actions مصرف می‌کند؛ اگر کم آمد cron را در `publish.yml` کم کنید.
- فایل‌های رسانه در گیت می‌مانند؛ هر چند وقت فایل‌های منتشرشده را پاک کنید.
