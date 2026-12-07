import os
import time
import threading
from flask import Flask
import telebot

BOT_TOKEN = os.getenv("BOT_TOKEN")
bot = telebot.TeleBot(BOT_TOKEN)
app = Flask(__name__)
START_TIME = time.time()

@app.route("/")
def home():
    uptime = int(time.time() - START_TIME)
    return f"Bot is alive! Uptime: {uptime}s", 200

@bot.message_handler(commands=["start", "ping"])
def handle_ping(message):
    uptime = int(time.time() - START_TIME)
    bot.reply_to(
        message,
        f"✅ بوت الاختبار شغال على Render!\n"
        f"⏱️ مدة التشغيل: {uptime} ثانية"
    )

def run_bot():
    bot.infinity_polling(skip_pending=True)

if __name__ == "__main__":
    threading.Thread(target=run_bot, daemon=True).start()
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
