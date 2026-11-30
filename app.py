import os
import asyncio
from flask import Flask, request
from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message, Update

# --- 1. ИНИЦИАЛИЗАЦИЯ ---
app = Flask(__name__)

# Берем токен из настроек Render
BOT_TOKEN = os.environ.get("TELEGRAM_TOKEN")
# ВАЖНО: Замени это на свой реальный адрес из логов Render!
RENDER_URL = "https://gift-bot-60ob.onrender.com" 

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# Обработчик команды /start
@dp.message(Command("start"))
async def cmd_start(message: Message):
    await message.answer("Привет! Я бот-снайпер. Я на связи и готов искать подарки!")

# --- 2. ВЕБ-СЕРВЕР ---
@app.route('/')
@app.route('/health')
def health():
    return "Bot is running", 200

# Этот маршрут Telegram будет вызывать, когда кто-то пишет боту
@app.route('/webhook', methods=['POST'])
def webhook():
    if request.headers.get('content-type') == 'application/json':
        json_string = request.get_data().decode('utf-8')
        update = Update.model_validate_json(json_string)
        # Передаем сообщение в диспетчер aiogram
        asyncio.run(dp.feed_update(bot, update))
        return '', 200
    else:
        return '', 403

# --- 3. ЗАПУСК ---
if __name__ == "__main__":
    # Устанавливаем вебхук при старте
    # Мы не используем await, так как это синхронный запуск
    webhook_url = f"{RENDER_URL}/webhook"
    asyncio.run(bot.set_webhook(webhook_url))
    print(f"Вебхук установлен на {webhook_url}")
    
    # Запускаем Flask (он будет работать 24/7 и принимать сообщения)
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
