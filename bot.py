import asyncio
import os
from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup, Message, WebAppInfo

# Берём токен из переменной окружения BOT_TOKEN (для облака/сервера),
# а при прямом запуске в IDLE используем запасное значение по умолчанию
BOT_TOKEN = os.getenv("BOT_TOKEN", "9213524257:AAE4fT-Hd8dcN4OXBvNxqW7YTs7Sr85J07I").strip()
WEB_APP_URL = "https://ticocampeonag.github.io/ColdClicer/"

# Создаём диспетчер до регистрации хендлеров через декоратор @dp.message(...)
dp = Dispatcher()


@dp.message(CommandStart())
async def start(message: Message) -> None:
    """Отправляет приветствие и кнопку запуска ColdCoin Mini App."""
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="❄Открыть приложение❄", web_app=WebAppInfo(url=WEB_APP_URL))]
        ]
    )
    await message.answer("☃Привет! Добро пожаловать в ColdCoin-лучий денежный кликер.", reply_markup=keyboard)


async def main() -> None:
    """Запускает long polling и аккуратно закрывает сессию при остановке."""
    if not BOT_TOKEN:
        raise RuntimeError("Не задан BOT_TOKEN.")

    bot = Bot(token=BOT_TOKEN)

    try:
        # Удаляем старые висящие webhook-настройки, чтобы polling стартовал чисто
        await bot.delete_webhook(drop_pending_updates=False)
        await dp.start_polling(bot)
    finally:
        await bot.session.close()


if __name__ == "__main__":
    asyncio.run(main())
