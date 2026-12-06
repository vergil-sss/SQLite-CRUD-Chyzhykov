# Бібліотека книг — лабораторна робота №6–7

**Чижиков Максим, КІ-31.**

Вебзастосунок на Python, Flask і SQLite. Додавання, перегляд, редагування
та видалення книг. Логіку бази даних винесено в `database_connector.py`.

## Запуск у Windows PowerShell

```powershell
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe app.py
```

Відкрити http://127.0.0.1:5000/ . База `data.db` створюється автоматично.
Зупинка сервера: Ctrl+C.

## Перевірка

```powershell
.\venv\Scripts\python.exe -m unittest -v
```

Тести використовують тимчасову базу даних. Результат локальної перевірки:
3 тести, OK. Повний журнал: `test-results.txt`.

## Файли

- `app.py` — маршрути та перевірка форм.
- `database_connector.py` — схема SQLite й CRUD.
- `templates/`, `static/` — український вебінтерфейс.
- `report.html` — звіт із SQL і повним кодом модуля БД; можна роздрукувати в PDF.
- `README.txt` — докладні інструкції та команди Git.
