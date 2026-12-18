# ابزارها
```mermaid
flowchart TD
  M[1 مانیتور پیج] --> I[3 ایده و تقویم]
  P[2 سیاست‌ها] --> I
  I --> V[4 ساخت رسانه] --> C[5 کپشن + کنترل کیفیت] --> A{تأیید شما} --> U[6 انتشار] --> S[7 آمار] --> R[8 تحلیل] --> I
  R --> D[9 داشبورد]
```
| ابزار | فایل | ورکفلو | خروجی |
|---|---|---|---|
| ۱ پیج | monitor.py | daily, weekly | profile.json, posts.json, followers.csv |
| ۲ سیاست | policies.py | weekly | rules/{video,photo,caption,links,story}.md |
| ۳ ایده | ideas.py | weekly | calendar.json, ideas.md |
| ۴ رسانه | دستی یا colab_video.ipynb | — | inbox/ |
| ۵ کپشن و QC | captions.py, qc.py | prepare | queue/*.json |
| تأیید | approve.py | approve | وضعیت approved |
| ۶ انتشار | publish.py | publish | پست و استوری |
| ۷ آمار | metrics.py | metrics | metrics.csv, posts_summary.csv |
| ۸ تحلیل | analyze.py | weekly | report.md, lessons.md |
| ۹ داشبورد | dashboard.py | همه | README |
| هشدار و توکن | alerts.py, refresh.py | همه، refresh-token | تلگرام، Secret |

وضعیت‌ها: `qc_failed → draft → approved → publishing → published` (یا `failed`, `rejected`, `manual`).
