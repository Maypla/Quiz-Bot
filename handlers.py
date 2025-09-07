from aiogram import types
from quiz_logic import new_quiz, process_answer, show_my_stats, show_general_stats
from keyboards import get_start_keyboard
from config import quiz_data
from database import get_quiz_state

async def cmd_start(message: types.Message):
    """Обработчик команды /start"""
    welcome_text = """
👋 Добро пожаловать в квиз-бот!

🎯 Проверьте свои знания
📊 Отслеживайте статистику  
🏆 Соревнуйтесь с другими игроками

Выберите действие:
"""
    await message.answer(welcome_text, reply_markup=get_start_keyboard())

async def cmd_quiz(message: types.Message):
    """Обработчик команды /quiz и кнопки 'Начать квиз'"""
    await message.answer("🎯 Давайте начнем квиз!")
    await new_quiz(message)

async def cmd_stats(message: types.Message):
    """Обработчик показа статистики"""
    await show_my_stats(message)

async def cmd_general_stats(message: types.Message):
    """Обработчик показа общей статистики"""
    await show_general_stats(message)

async def handle_answer(callback: types.CallbackQuery):
    """Обработчик ответов на вопросы"""
    answer_index = int(callback.data.split("_")[1])
    state = await get_quiz_state(callback.from_user.id)
    current_question_index = state['question_index']
    correct_index = quiz_data[current_question_index]['correct_option']
    
    is_correct = answer_index == correct_index
    await process_answer(callback, is_correct, answer_index)
    await callback.answer()