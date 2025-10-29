import time
import schedule
import telebot
from environs import Env
from parser import context

env = Env()
env.read_env()

BOT_TOKEN = env.str("BOT_TOKEN")
CHANNEL_ID = env.str("CHANNEL")

bot = telebot.TeleBot(BOT_TOKEN)

def send_news():
    news_message = f"""
📰 <b>{context['title']}</b>

{context['description']}

🔗 <a href="{context['link']}">Read more</a>
"""
    bot.send_message(CHANNEL_ID, news_message, parse_mode="HTML")
    print("News sent!")


schedule.every(24).hours.do(send_news)

print("Polling")
while True:
    schedule.run_pending()
    time.sleep(1)

    
