import telebot
from telebot import types
import time

# Замените на ваш токен от BotFather
TOKEN = '7986801793:AAEQFALlfQKW7YJk4vByu6LaEUn6q0x6fMM'

# Замените на юзернейм вашего канала (с символом @)
CHANNEL_ID = '@endo_daroshana'

# Это значение мы получим позже
PDF_FILE_ID = 'BQACAgIAAxkBAAMDaNpnSzUpRbCY9wZq0vtHfaS7VZQAAl-HAAKBotBKcS9BphC08_42BA'

bot = telebot.TeleBot(TOKEN)

# Проверка подписки
def check_subscription(user_id):
    try:
        member = bot.get_chat_member(CHANNEL_ID, user_id)
        if member.status in ['member', 'administrator', 'creator']:
            return True
        return False
    except:
        return False

# Обработчик команды /start
@bot.message_handler(commands=['start'])
def start(message):
    keyboard = types.InlineKeyboardMarkup()
    channel_button = types.InlineKeyboardButton(
        text="Подписаться на канал", 
        url=f"https://t.me/{CHANNEL_ID[1:]}"
    )
    check_button = types.InlineKeyboardButton(
        text="Проверить подписку ✅", 
        callback_data="check_subscription"
    )
    keyboard.add(channel_button)
    keyboard.add(check_button)
    
    welcome_text = """
    👋 Привет! Я подготовила подарок для тебя.

    Чтобы получить файл:
    1️⃣ Подпишитесь на мой канал
    2️⃣ Нажмите кнопку проверки подписки
    """
    
    bot.send_message(
        message.chat.id, 
        welcome_text, 
        reply_markup=keyboard,
        parse_mode='HTML'
    )



# Обработчик нажатия кнопки проверки подписки
@bot.callback_query_handler(func=lambda call: call.data == "check_subscription")
def callback_check(call):
    if check_subscription(call.from_user.id):
        bot.send_document(call.message.chat.id, PDF_FILE_ID)
        bot.answer_callback_query(
            call.id, 
            "Спасибо за подписку! Лови файл 📚"
        )
    else:
        bot.answer_callback_query(
            call.id, 
            "❌ Вы не подписаны на канал! Подпишитесь и попробуйте снова.", 
            show_alert=True
        )

# Запуск бота
if __name__ == '__main__':
    while True:
        try:
            bot.polling(none_stop=True)
        except Exception as e:
            print(f"Произошла ошибка: {e}")
            time.sleep(15)