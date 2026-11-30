
import telebot

TOKEN = "توکن_ربات_اینجا"

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    text = """
🏡 به املاک فقه‌زاده خوش آمدید

خرید و فروش انواع ملک در پیرانشهر

🏠 خرید و فروش خانه
🏢 آپارتمان
🌳 زمین و باغ
🏬 مغازه و ملک تجاری

برای دریافت مشاوره با ما در ارتباط باشید.

📞 تماس: 09142094261
"""
    bot.reply_to(message, text)

@bot.message_handler(func=lambda message: True)
def menu(message):
    bot.reply_to(message, "🏡 املاک فقه‌زاده\nبرای مشاوره با ما تماس بگیرید:\n09142094261")

bot.infinity_polling()
