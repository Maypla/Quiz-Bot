from aiogram import types
from aiogram.utils.keyboard import InlineKeyboardBuilder, ReplyKeyboardBuilder

def generate_options_keyboard(answer_options, right_answer):
    """Генерация инлайн-клавиатуры с вариантами ответов"""
    builder = InlineKeyboardBuilder()

    for i, option in enumerate(answer_options):
        builder.add(types.InlineKeyboardButton(
            text=option,
            callback_data=f"answer_{i}")
        )

    builder.adjust(1)
    return builder.as_markup()

def get_start_keyboard():
    """Генерация клавиатуры для стартового меню"""
    builder = ReplyKeyboardBuilder()
    builder.add(
        types.KeyboardButton(text="🎯 Начать квиз"),
        types.KeyboardButton(text="📊 Моя статистика"),
        types.KeyboardButton(text="📈 Общая статистика")
    )
    builder.adjust(1)
    return builder.as_markup(resize_keyboard=True)