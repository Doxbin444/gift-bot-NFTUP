import telebot
from telebot import types
import random
import time
import os
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

# ОБХОД БЛОКИРОВКИ DNS (Зеркало Telegram)
telebot.apihelper.API_URL = "https://api.telegram.org/bot{0}/{1}"

# Берем данные из переменных окружения Bothost
BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = int(os.getenv("ADMIN_ID"))

bot = telebot.TeleBot(BOT_TOKEN)

# Настройка стабильного подключения
session = requests.Session()
retry = Retry(connect=3, backoff_factor=0.5)
adapter = HTTPAdapter(max_retries=retry)
session.mount('http://', adapter)
session.mount('https://', adapter)
bot.session = session

# --- НАСТРОЙКИ ИГРЫ ---
CHANCE = 100  # Временно 100% для теста! Потом поменяешь на 0.1
COOLDOWN = 3600  # 1 час
last_drop_time = {}

@bot.message_handler(content_types=['text', 'photo', 'video', 'sticker'])
def handle_message(message):
    # Игнорируем команды и сообщения от ботов
    if message.text and message.text.startswith('/'):
        return
    if message.from_user.is_bot:
        return
        
    user_id = message.from_user.id
    current_time = time.time()
    
    # Проверка кулдауна
    if user_id in last_drop_time:
        if current_time - last_drop_time[user_id] < COOLDOWN:
            return

    # Генерируем шанс
    if random.uniform(0, 100) <= CHANCE:
        last_drop_time[user_id] = current_time
        
        # Сообщение в чат
        win_text = (
            f"🥳 Поздравляю!\n"
            f"🎁 Ты выиграл мишку🧸 от @russiasova\n"
            f"✅ Подарок отправлен.\n\n"
            f"⭐️ заработать денег на тик токе можно тут : @nftupcomment_bot\n\n"
            f"‼️ пишите сообщения в чате, и получайте возможность так же залутать мишку"
        )
        bot.reply_to(message, win_text)
        
        # Уведомление тебе в личку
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
