import telebot

TOKEN = "TOKEN-И-ТУРО-ИНЧО-МОН"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "Салом! Ман боти ту ҳастам 🔥")

@bot.message_handler(func=lambda m: True)
def echo(message):
    bot.send_message(message.chat.id, "Ту навиштӣ: " + message.text)

bot.polling(none_stop=True)
