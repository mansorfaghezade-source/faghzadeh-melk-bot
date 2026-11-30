import telebot

TOKEN = 9212754479:AAHyoLiUSU03WOFhidVwMysdHTVeFg_5Q7w

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    keyboard = telebot.types.ReplyKeyboardMarkup(
        resize_keyboard=True
    )

    keyboard.row("🏠 خرید ملک", "🏡 فروش ملک")
    keyboard.row("🌳 زمین و باغ", "🏢 آپارتمان")
    keyboard.row("📞 تماس با املاک")

    bot.send_message(
        message.chat.id,
        "🏡 به املاک فقه‌زاده خوش آمدید!\n\n"
        "خرید و فروش انواع ملک در پیرانشهر",
        reply_markup=keyboard
    )

@bot.message_handler(func=lambda message: True)
def menu(message):
    if message.text == "📞 تماس با املاک":
        bot.reply_to(
            message,
            "📞 شماره تماس:\n09142094261"
        )
    else:
        bot.reply_to(
            message,
            "برای ثبت درخواست ملک، لطفاً با املاک فقه‌زاده تماس بگیرید:\n"
            "09142094261"
        )

bot.infinity_polling()
