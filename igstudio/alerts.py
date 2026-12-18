import os, requests

def send(text):
    """پیشنهاد ه: هشدار تلگرام. اگر تنظیم نشده باشد فقط در لاگ چاپ می‌شود."""
    print("ALERT:", text)
    token, chat = os.environ.get("TELEGRAM_BOT_TOKEN"), os.environ.get("TELEGRAM_CHAT_ID")
    if token and chat:
        try:
            requests.post(f"https://api.telegram.org/bot{token}/sendMessage",
                          data={"chat_id": chat, "text": text[:4000]}, timeout=30)
        except requests.RequestException as e:
            print("telegram failed:", type(e).__name__)
