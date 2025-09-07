# Конфигурация бота
API_TOKEN = 'TOKEN_HERE'
DB_NAME = 'quiz_bot.db'

# Структура квиза
quiz_data = [
    {
        'question': 'Что такое Python?',
        'options': ['Тип данных', 'Язык программирования', 'Музыкальный инструмент', 'Змея на английском'],
        'correct_option': 1
    },
    {
        'question': 'Какой тип данных используется для хранения целых чисел?',
        'options': ['float', 'str', 'int', 'natural'],
        'correct_option': 2
    },
    {
        'question': 'Что означает PEP в Python?',
        'options': ['Python Error Protocol', 'Python Enhancement Proposal', 'Python Example Project', 'Python Extension Package'],
        'correct_option': 1
    },
    {
        'question': 'Какой оператор используется для возведения в степень?',
        'options': ['^', 'pow', '**', '//'],
        'correct_option': 2
    },
    {
        'question': 'Как создать пустой список в Python?',
        'options': ['{}', '[]', '()', 'list()'],
        'correct_option': 1
    },
    {
        'question': 'Какой метод используется для добавления элемента в конец списка?',
        'options': ['add()', 'insert()', 'append()', 'extend()'],
        'correct_option': 2
    },
    {
        'question': 'Что выведет print(len("Hello"))?',
        'options': ['5', '4', '6', 'Ошибка'],
        'correct_option': 0
    },
    {
        'question': 'Какой тип данных является изменяемым (mutable)?',
        'options': ['str', 'tuple', 'int', 'list'],
        'correct_option': 3
    },
    {
        'question': 'Что означает индекс -1 в Python?',
        'options': ['Первый элемент', 'Ошибка', 'Последний элемент', 'Пустой элемент'],
        'correct_option': 2
    },
    {
        'question': 'Какой оператор используется для проверки принадлежности элемента?',
        'options': ['is', 'has', 'in', 'contains'],
        'correct_option': 2
    },
    {
        'question': 'Что такое lambda в Python?',
        'options': ['Переменная', 'Цикл', 'Условие', 'Анонимная функция'],
        'correct_option': 3
    },
    {
        'question': 'Какой метод используется для разделения строки?',
        'options': ['divide()', 'separate()', 'split()', 'break()'],
        'correct_option': 2
    },
    {
        'question': 'Что выведет print(type([]))?',
        'options': ['<class "array">', '<class "list">', '<class "tuple">', '<class "dict">'],
        'correct_option': 1
    },
    {
        'question': 'Какое ключевое слово используется для создания функции?',
        'options': ['function', 'func', 'def', 'define'],
        'correct_option': 2
    },
    {
        'question': 'Что делает оператор // в Python?',
        'options': ['Обычное деление', 'Остаток от деления', 'Целочисленное деление', 'Возведение в степень'],
        'correct_option': 2
    }
]