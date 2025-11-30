# Генератор отчётов о производительности разработчиков

Небольшое консольное приложение, которое принимает один или несколько CSV-файлов с данными о сотрудниках, объединяет их и формирует отчёт по выбранному типу (например, «performance»).  
Результат выводится в виде таблицы в терминал.

## Установка и запуск

1. Клонировать репозиторий:
git clone https://github.com/MooNMaN304/TestTask
cd TestTask
2. Создать и активировать виртуальное окружение:
python -m venv venv
3. Установить приложение (использует pyproject.toml):
pip install .
4. Запуск приложения:
python main.py --files data1.csv data2.csv --report performance

Запуск тестов:
pytest

Покрытие тестами:
coverage run -m pytest
coverage report -m