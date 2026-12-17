import telebot

bot = telebot.TeleBot("YOUR_TOKEN")

@bot.message_handler(commands=
['start'])
def welcome(message):
    bot.reply_to(message, "أهلاً وسهلاً بك عزيزي 👑")

bot.infinity_polling()
