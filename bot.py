import telebot

TOKEN = "9298481507:AAE7aHVKndQBZE3X96OMvFmDTW6nsqj-G2I"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "Салом! Ман боти ту хастам")

@bot.message_handler(func=lambda m: True)
def echo(message):
    bot.send_message(message.chat.id, "Ту навишти: " + message.text)

bot.polling(none_stop=True)
