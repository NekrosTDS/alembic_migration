# PythonProject (FastAPI example)

Инструкции по запуску и применению миграций (SQLite пример):

1. Установите зависимости:

```cmd
python -m pip install -r requirements.txt
```

2. Примените миграции (создаст файл test.db рядом с проектом):

```cmd
python apply_migrations.py
```

3. Тесты (если установлены pytest):

```cmd
pytest -q
```

