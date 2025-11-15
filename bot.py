import telebot
from bot_logic import gen_pass, gen_emoje, gen_money      

    # Замени 'TOKEN' на токен твоего бота
    # Этот токен ты получаешь от BotFather, чтобы бот мог работать
bot = telebot.TeleBot("token")
    
@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, f'Привет! Я бот {bot.get_me().first_name}!(/hello, /bye, /password, /emoje, /heh, /money)')


@bot.message_handler(commands=['heh'])
def send_heh(message):
    count_heh = int(message.text.split()[1]) if len(message.text.split()) > 1 else 5
    bot.reply_to(message, "he" * count_heh)    


@bot.message_handler(commands=['hello'])
def send_hello(message):
    bot.reply_to(message, "Привет! Как дела?")
    
@bot.message_handler(commands=['bye'])
def send_bye(message):
    bot.reply_to(message, "Пока! Удачи!")
    
@bot.message_handler(commands=['password'])
def send_password(message):
    bot.reply_to(message, f"ваш сгенерированный пароль: {gen_pass(10)}")

@bot.message_handler(commands=['emoje'])
def send_emoje(message):
    bot.reply_to(message, f"ваш случайный смайлик: {gen_emoje()}")

@bot.message_handler(commands=['money'])
def send_money(message):
    bot.reply_to(message, f"вам выпал(а): {gen_money()}")
        


@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, message.text)
    
bot.polling()