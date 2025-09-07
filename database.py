import aiosqlite
import logging
from config import DB_NAME

async def create_table():
    """Создание таблиц для хранения состояния квиза и результатов"""
    async with aiosqlite.connect(DB_NAME) as db:
        # Таблица состояний квиза
        await db.execute('''CREATE TABLE IF NOT EXISTS quiz_state (
            user_id INTEGER PRIMARY KEY, 
            question_index INTEGER,
            correct_answers INTEGER DEFAULT 0,
            total_questions INTEGER DEFAULT 0
        )''')
        
        # Таблица результатов
        await db.execute('''CREATE TABLE IF NOT EXISTS quiz_results (
            user_id INTEGER PRIMARY KEY,
            username TEXT,
            first_name TEXT,
            last_name TEXT,
            correct_answers INTEGER,
            total_questions INTEGER,
            percentage REAL,
            completed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )''')
        
        await db.commit()

async def get_quiz_index(user_id):
    """Получение текущего индекса вопроса для пользователя"""
    try:
        async with aiosqlite.connect(DB_NAME) as db:
            async with db.execute('SELECT question_index FROM quiz_state WHERE user_id = ?', (user_id,)) as cursor:
                results = await cursor.fetchone()
                return results[0] if results else 0
    except Exception as e:
        logging.error(f"Ошибка при получении индекса квиза для пользователя {user_id}: {e}")
        return 0

async def update_quiz_index(user_id, index):
    """Обновление индекса текущего вопроса для пользователя"""
    async with aiosqlite.connect(DB_NAME) as db:
        await db.execute('INSERT OR REPLACE INTO quiz_state (user_id, question_index) VALUES (?, ?)', (user_id, index))
        await db.commit()

async def get_quiz_state(user_id):
    """Получение полного состояния квиза пользователя"""
    async with aiosqlite.connect(DB_NAME) as db:
        async with db.execute('''SELECT question_index, correct_answers, total_questions 
                                FROM quiz_state WHERE user_id = ?''', (user_id,)) as cursor:
            result = await cursor.fetchone()
            if result:
                return {'question_index': result[0], 'correct_answers': result[1], 'total_questions': result[2]}
            else:
                return {'question_index': 0, 'correct_answers': 0, 'total_questions': 0}

async def update_quiz_state(user_id, question_index, correct_answers, total_questions):
    """Обновление состояния квиза"""
    async with aiosqlite.connect(DB_NAME) as db:
        await db.execute('''INSERT OR REPLACE INTO quiz_state 
                           (user_id, question_index, correct_answers, total_questions) 
                           VALUES (?, ?, ?, ?)''', 
                        (user_id, question_index, correct_answers, total_questions))
        await db.commit()

async def save_quiz_result(user_id, username, first_name, last_name, correct_answers, total_questions):
    """Сохранение результата квиза"""
    percentage = (correct_answers / total_questions * 100) if total_questions > 0 else 0
    
    async with aiosqlite.connect(DB_NAME) as db:
        await db.execute('''INSERT OR REPLACE INTO quiz_results 
                           (user_id, username, first_name, last_name, correct_answers, total_questions, percentage) 
                           VALUES (?, ?, ?, ?, ?, ?, ?)''', 
                        (user_id, username, first_name, last_name, correct_answers, total_questions, percentage))
        await db.commit()

async def get_user_result(user_id):
    """Получение результата пользователя"""
    async with aiosqlite.connect(DB_NAME) as db:
        async with db.execute('''SELECT correct_answers, total_questions, percentage, completed_at 
                                FROM quiz_results WHERE user_id = ?''', (user_id,)) as cursor:
            return await cursor.fetchone()

async def get_top_results(limit=10):
    """Получение топ результатов"""
    async with aiosqlite.connect(DB_NAME) as db:
        async with db.execute('''SELECT username, first_name, last_name, correct_answers, total_questions, percentage 
                                FROM quiz_results 
                                ORDER BY percentage DESC, correct_answers DESC 
                                LIMIT ?''', (limit,)) as cursor:
            return await cursor.fetchall()

async def get_user_statistics(user_id):
    """Получение общей статистики пользователя относительно других игроков"""
    async with aiosqlite.connect(DB_NAME) as db:
        # Получаем результат пользователя
        async with db.execute('''SELECT percentage FROM quiz_results WHERE user_id = ?''', (user_id,)) as cursor:
            user_result = await cursor.fetchone()
            
        if not user_result:
            return None
            
        user_percentage = user_result[0]
        
        # Получаем общее количество игроков
        async with db.execute('''SELECT COUNT(*) FROM quiz_results''') as cursor:
            total_players = (await cursor.fetchone())[0]
        
        # Получаем количество игроков с худшим результатом
        async with db.execute('''SELECT COUNT(*) FROM quiz_results WHERE percentage < ?''', (user_percentage,)) as cursor:
            worse_players = (await cursor.fetchone())[0]
        
        # Получаем среднее значение всех результатов
        async with db.execute('''SELECT AVG(percentage) FROM quiz_results''') as cursor:
            avg_percentage = (await cursor.fetchone())[0]
        
        # Получаем максимальный результат
        async with db.execute('''SELECT MAX(percentage) FROM quiz_results''') as cursor:
            max_percentage = (await cursor.fetchone())[0]
        
        # Получаем минимальный результат  
        async with db.execute('''SELECT MIN(percentage) FROM quiz_results''') as cursor:
            min_percentage = (await cursor.fetchone())[0]
        
        return {
            'user_percentage': user_percentage,
            'total_players': total_players,
            'worse_players': worse_players,
            'better_than_percent': (worse_players / total_players * 100) if total_players > 0 else 0,
            'avg_percentage': avg_percentage,
            'max_percentage': max_percentage,
            'min_percentage': min_percentage
        }

async def clear_quiz_state(user_id):
    """Очистка состояния квиза для пользователя"""
    async with aiosqlite.connect(DB_NAME) as db:
        await db.execute('DELETE FROM quiz_state WHERE user_id = ?', (user_id,))
        await db.commit()