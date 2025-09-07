import asyncio
import logging
from aiogram import Bot, Dispatcher
from aiogram.filters.command import Command
from aiogram import F

from config import API_TOKEN
from database import create_table
from handlers import cmd_start, cmd_quiz, cmd_stats, cmd_general_stats, handle_answer

# Включаем логирование
logging.basicConfig(level=logging.INFO)

# Объект бота
bot = Bot(token=API_TOKEN)
# Диспетчер
dp = Dispatcher()

# Регистрация обработчиков
dp.message.register(cmd_start, Command("start"))
dp.message.register(cmd_quiz, F.text == "🎯 Начать квиз")
dp.message.register(cmd_quiz, Command("quiz"))
dp.message.register(cmd_stats, F.text == "📊 Моя статистика")
dp.message.register(cmd_stats, Command("stats"))
dp.message.register(cmd_general_stats, F.text == "📈 Общая статистика")
dp.message.register(cmd_general_stats, Command("general"))
dp.callback_query.register(handle_answer, F.data.startswith("answer_"))

async def main():
    """Запуск бота"""
    # Создание таблицы базы данных
    await create_table()
    
    # Запуск поллинга
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())