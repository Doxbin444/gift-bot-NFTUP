import telebot
from telebot import types
import random
import time
import os

# Берем токен и ID из переменных окружения Bothost (безопасно)
BOT_TOKEN = os.getenv("9153996072:AAFHt9ZwEc5Iz4zD5pnefY_rF9qKhgDDVf0")
ADMIN_ID = int(os.getenv("7748053828"))

bot = telebot.TeleBot(BOT_TOKEN)

CHANCE = 0.1  # Шанс 0.1%
COOLDOWN = 3600  # 1 час
last_drop_time = {}

@bot.message_handler(content_types=['text', 'photo', 'video', 'sticker'])
def handle_message(message):
    if message.text and message.text.startswith('/'):
        return
    
    if message.from_user.is_bot:
        return
        
    user_id = message.from_user.id
    current_time = time.time()
    
    if user_id in last_drop_time:
        if current_time - last_drop_time[user_id] < COOLDOWN:
            return

    if random.uniform(0, 100) <= CHANCE:
        last_drop_time[user_id] = current_time
        
        win_text = (
            f"🥳 Поздравляю!\n"
            f"🎁 Ты выиграл мишку🧸 от @russiasova\n"
            f"✅ Подарок отправлен.\n\n"
            f"⭐️ заработать денег на тик токе можно тут : @nftupcomment_bot\n\n"
            f"‼️ пишите сообщения в чате, и получайте возможность так же залутать мишку"
        )
        bot.reply_to(message, win_text)
        
        admin_text = (
            f"🔔 <b>Новый выигрыш мишки!</b>\n\n"
            f"👤 Пользователь: {message.from_user.first_name} (@{message.from_user.username})\n"
            f"🆔 ID: <code>{user_id}</code>\n\n"
            f"<i>Зайди в его профиль и отправь ему мишку!</i>"
        )
        
        try:
            bot.send_message(ADMIN_ID, admin_text, parse_mode="HTML")
        except Exception as e:
            print(f"Не удалось отправить уведомление админу: {e}")

bot.infinity_polling()
