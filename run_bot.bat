@echo off
echo ================================
echo     КВИЗ-БОТ НА PYTHON
echo ================================
echo.
echo Проверяем Python...
py --version
if errorlevel 1 (
    echo ❌ Python не найден! Установите Python с python.org
    pause
    exit /b 1
)
echo ✅ Python найден
echo.
echo Проверяем библиотеки...
py -c "import aiogram, aiosqlite; print('✅ Все библиотеки установлены')" 2>nul
if errorlevel 1 (
    echo ❌ Библиотеки не установлены. Устанавливаем...
    py -m pip install aiogram aiosqlite
    echo ✅ Библиотеки установлены
) else (
    echo ✅ Все библиотеки уже установлены
)
echo.
echo ================================
echo Запускаем квиз-бота...
echo ================================
echo Для остановки нажмите Ctrl+C
echo.
py main.py
echo.
echo Бот остановлен.
pause
