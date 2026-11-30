import os
import asyncio
import threading
from flask import Flask
from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message

# --- 1. ВЕБ-СЕРВЕР ДЛЯ RENDER (чтобы сервис не падал) ---
app = Flask(__name__)

@app.route('/')
@app.route('/health')
def health():
    return "Bot is running", 200

def run_flask():
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)

# --- 2. БОТ (РАБОТАЕТ В ФОНЕ) ---
async def main_bot():
    bot_token = os.environ.get("TELEGRAM_TOKEN")
    if not bot_token:
        print("ОШИБКА: Нет токена TELEGRAM_TOKEN")
        return
        
    bot = Bot(token=bot_token)
    dp = Dispatcher()

    @dp.message(Command("start"))
    async def cmd_start(message: Message):
        await message.answer("Привет! Я бот-снайпер. Я на связи и готов искать подарки!")

    print("Бот запущен (polling)...")
    await dp.start_polling(bot)

def start_bot():
    # Запускаем бота в отдельном потоке
    asyncio.run(main_bot())

# --- 3. ЗАПУСК ---
if __name__ == "__main__":
    # Запускаем бота в фоновом потоке
    bot_thread = threading.Thread(target=start_bot)
    bot_thread.daemon = True
    bot_thread.start()
    
    # Запускаем Flask (он держит порт, чтобы Render был доволен)
    run_flask()
