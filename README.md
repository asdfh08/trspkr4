# Контрольная работа №4 — FastAPI

## Установка
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Задание 9.1 — Alembic миграции
```bash
cd task_9_1
alembic upgrade head
uvicorn main:app --reload
```

## Задание 10.1 — Кастомные исключения
```bash
cd task_10_1
uvicorn main:app --reload --port 8001
# GET /check/-5  → 400
# GET /items/99  → 404
# GET /items/1   → 200
```

## Задание 10.2 — Валидация данных
```bash
cd task_10_2
uvicorn main:app --reload --port 8002
# POST /register → 201 (валидные данные)
# POST /register → 422 (невалидные данные)
```

## Задания 11.1 и 11.2 — Тесты
```bash
cd task_11
pytest tests/ -v
```
