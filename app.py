import os
import asyncio
from flask import Flask, request
from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message, Update

app = Flask(__name__)

BOT_TOKEN = os.environ.get("TELEGRAM_TOKEN")
RENDER_URL = "https://gift-bot-60ob.onrender.com" 

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def cmd_start(message: Message):
    await message.answer("Привет! Я бот-снайпер. Я на связи и готов искать подарки!")

loop = asyncio.new_event_loop()
asyncio.set_event_loop(loop)

@app.route('/')
@app.route('/health')
def health():
    return "Bot is running", 200

@app.route('/webhook', methods=['POST'])
def webhook():
    if request.headers.get('content-type') == 'application/json':
        json_string = request.get_data().decode('utf-8')
        update = Update.model_validate_json(json_string)
        asyncio.run_coroutine_threadsafe(dp.feed_update(bot, update), loop)
        return '', 200
    else:
        return '', 403

if __name__ == "__main__":
    webhook_url = f"{RENDER_URL}/webhook"
    loop.run_until_complete(bot.set_webhook(webhook_url))
    print(f"Вебхук установлен на {webhook_url}")
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
