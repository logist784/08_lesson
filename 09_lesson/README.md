# Автотесты для работы с БД

## Настройка окружения

1. Установите зависимости:
```bash
pip install -r requirements.txt
```

2. Создайте файл `.env` в папке `09_lesson`:
```bash
cd 09_lesson
touch .env
```

3. Укажите строку подключения к БД в файле `.env`:
```
DATABASE_URL=postgresql://myuser:mypassword@localhost:5432/mydatabase
```

Где:
- `myuser` - имя пользователя БД
- `mypassword` - пароль БД
- `localhost:5432` - хост и порт
- `mydatabase` - имя базы данных

## Запуск тестов

```bash
pytest 09_lesson
```

## Структура тестов

- `test_student_create.py` - тест на добавление студента
- `test_student_update.py` - тест на изменение студента
- `test_student_delete.py` - тест на удаление студента

Все тесты автоматически очищают созданные данные после выполнения.

