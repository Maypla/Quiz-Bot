from config import quiz_data
from database import (get_quiz_state, update_quiz_state, save_quiz_result, 
                     clear_quiz_state, get_user_result, get_user_statistics)
from keyboards import generate_options_keyboard
import logging

async def get_question(message, user_id):
    """Отправка текущего вопроса пользователю"""
    try:
        state = await get_quiz_state(user_id)
        current_question_index = state['question_index']
        
        if current_question_index >= len(quiz_data):
            await message.answer("Квиз уже завершен!")
            return
        
        correct_index = quiz_data[current_question_index]['correct_option']
        opts = quiz_data[current_question_index]['options']
        kb = generate_options_keyboard(opts, opts[correct_index])
        
        progress = f"Вопрос {current_question_index + 1} из {len(quiz_data)}"
        question_text = f"{progress}\n\n{quiz_data[current_question_index]['question']}"
        
        await message.answer(question_text, reply_markup=kb)
    except Exception as e:
        logging.error(f"Ошибка при отправке вопроса: {e}")
        await message.answer("Произошла ошибка. Попробуйте снова.")

async def new_quiz(message):
    """Начало нового квиза"""
    try:
        user_id = message.from_user.id
        await clear_quiz_state(user_id)
        await update_quiz_state(user_id, 0, 0, 0)
        await get_question(message, user_id)
    except Exception as e:
        logging.error(f"Ошибка при создании нового квиза: {e}")
        await message.answer("Произошла ошибка при создании квиза. Попробуйте снова.")

async def process_answer(callback, is_correct, answer_index):
    """Обработка ответа пользователя"""
    try:
        user_id = callback.from_user.id
        state = await get_quiz_state(user_id)
        current_question_index = state['question_index']
        correct_answers = state['correct_answers']
        total_questions = state['total_questions'] + 1
        
        if is_correct:
            correct_answers += 1
        
        # Получаем текст выбранного ответа
        answer_text = quiz_data[current_question_index]['options'][answer_index]
        
        # Удаляем кнопки и добавляем текст выбранного ответа
        progress = f"Вопрос {current_question_index + 1} из {len(quiz_data)}"
        await callback.bot.edit_message_text(
            chat_id=user_id,
            message_id=callback.message.message_id,
            text=f"{progress}\n\n{quiz_data[current_question_index]['question']}\n\n✅ Ваш ответ: {answer_text}",
            reply_markup=None
        )
        
        # Отправляем результат
        if is_correct:
            await callback.message.answer("✅ Верно!")
        else:
            correct_option = quiz_data[current_question_index]['correct_option']
            await callback.message.answer(f"❌ Неправильно. Правильный ответ: {quiz_data[current_question_index]['options'][correct_option]}")

        # Переход к следующему вопросу
        current_question_index += 1
        await update_quiz_state(user_id, current_question_index, correct_answers, total_questions)

        if current_question_index < len(quiz_data):
            await get_question(callback.message, user_id)
        else:
            # Завершение квиза
            await finish_quiz(callback.message, user_id, correct_answers, total_questions)
    except Exception as e:
        logging.error(f"Ошибка при обработке ответа: {e}")
        await callback.message.answer("Произошла ошибка. Попробуйте снова.")

async def finish_quiz(message, user_id, correct_answers, total_questions):
    """Завершение квиза и сохранение результата"""
    try:
        user = message.from_user
        username = user.username or "Без username"
        first_name = user.first_name or ""
        last_name = user.last_name or ""
        
        percentage = (correct_answers / total_questions * 100) if total_questions > 0 else 0
        
        # Сохраняем результат
        await save_quiz_result(user_id, username, first_name, last_name, correct_answers, total_questions)
        
        # Очищаем состояние
        await clear_quiz_state(user_id)
        
        # Отправляем итоги
        result_text = f"""
🎉 Квиз завершен!

📊 Ваш результат:
Правильных ответов: {correct_answers} из {total_questions}
Процент правильных ответов: {percentage:.1f}%

{get_result_emoji(percentage)} {get_result_comment(percentage)}
"""
        
        await message.answer(result_text)
    except Exception as e:
        logging.error(f"Ошибка при завершении квиза: {e}")
        await message.answer("Произошла ошибка при сохранении результата.")

async def show_my_stats(message):
    """Показать статистику пользователя"""
    try:
        user_id = message.from_user.id
        result = await get_user_result(user_id)
        
        if result:
            correct_answers, total_questions, percentage, completed_at = result
            stats_text = f"""
📈 Ваша статистика:

Последний результат:
✅ Правильных ответов: {correct_answers} из {total_questions}
📊 Процент: {percentage:.1f}%
📅 Дата прохождения: {completed_at}

{get_result_emoji(percentage)} {get_result_comment(percentage)}
"""
        else:
            stats_text = "📊 У вас пока нет результатов. Пройдите квиз!"
        
        await message.answer(stats_text)
    except Exception as e:
        logging.error(f"Ошибка при показе статистики: {e}")
        await message.answer("Произошла ошибка при загрузке статистики.")

async def show_general_stats(message):
    """Показать общую статистику относительно других игроков"""
    try:
        user_id = message.from_user.id
        stats = await get_user_statistics(user_id)
        
        if not stats:
            await message.answer("📈 У вас пока нет результатов. Пройдите квиз, чтобы увидеть общую статистику!")
            return
        
        user_percentage = stats['user_percentage']
        total_players = stats['total_players']
        better_than_percent = stats['better_than_percent']
        avg_percentage = stats['avg_percentage']
        max_percentage = stats['max_percentage']
        min_percentage = stats['min_percentage']
        
        # Определяем статус игрока
        if better_than_percent >= 90:
            status = "🏆 ТОП игрок!"
        elif better_than_percent >= 75:
            status = "🥇 Отличный результат!"
        elif better_than_percent >= 50:
            status = "🥈 Хороший результат!"
        elif better_than_percent >= 25:
            status = "🥉 Средний результат"
        else:
            status = "💪 Есть куда расти!"
        
        stats_text = f"""
📈 Общая статистика игроков:

🎯 Ваш результат: {user_percentage:.1f}%
📊 Всего игроков: {total_players}

🏅 {status}
Ваш результат лучше {better_than_percent:.1f}% других игроков!

📋 Статистика по всем игрокам:
• Средний результат: {avg_percentage:.1f}%
• Лучший результат: {max_percentage:.1f}%
• Худший результат: {min_percentage:.1f}%
"""
        
        await message.answer(stats_text)
    except Exception as e:
        logging.error(f"Ошибка при показе общей статистики: {e}")
        await message.answer("Произошла ошибка при загрузке общей статистики.")

def get_result_emoji(percentage):
    """Получить эмодзи по результату"""
    if percentage >= 90:
        return "🏆"
    elif percentage >= 70:
        return "🥉"
    elif percentage >= 50:
        return "👍"
    else:
        return "💪"

def get_result_comment(percentage):
    """Получить комментарий по результату"""
    if percentage >= 90:
        return "Превосходно! Вы эксперт!"
    elif percentage >= 70:
        return "Хорошо! Неплохие знания!"
    elif percentage >= 50:
        return "Неплохо! Есть куда расти!"
    else:
        return "Стоит подучиться!"