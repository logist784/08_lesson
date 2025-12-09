# Автотесты для API Yougile

## Настройка окружения

1. Установите зависимости:
```bash
pip install -r requirements.txt
```

2. Создайте файл `.env` на основе `.env.example`:
```bash
cp .env.example .env
```

3. Укажите ваш токен Yougile в файле `.env`:
```
YOUGILE_API_TOKEN=your_token_here
```

## Запуск тестов

```bash
pytest 08_lesson
```

## Структура тестов

- `test_projects_post.py` - тесты для POST /api-v2/projects
- `test_projects_put.py` - тесты для PUT /api-v2/projects/{id}
- `test_projects_get.py` - тесты для GET /api-v2/projects/{id}

Каждый файл содержит позитивные и негативные тесты.

## Инструкция для наставника

Подробная инструкция по настройке и запуску тестов находится в файле `INSTRUCTIONS.md`.
