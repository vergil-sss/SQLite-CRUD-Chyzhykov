ЛАБОРАТОРНА РОБОТА №6–7. БІБЛІОТЕКА КНИГ

Запуск (Windows PowerShell, у папці проєкту):
  python -m venv venv
  .\venv\Scripts\python.exe -m pip install -r requirements.txt
  .\venv\Scripts\python.exe app.py
Відкрийте http://127.0.0.1:5000/ . Зупинка сервера: Ctrl+C.
Активація середовища не потрібна, оскільки команди прямо використовують його Python.
База data.db створюється автоматично поруч із app.py. Каталог спочатку порожній.

Перевірка:
  .\venv\Scripts\python.exe -m unittest -v
Тести працюють з тимчасовою БД та не змінюють книги у вашому каталозі.

Ручна перевірка: додайте книгу → перегляньте таблицю → змініть статус
через «Редагувати» → перезапустіть сервер і перевірте збереження → видаліть книгу.

GitHub (виконати після створення власного порожнього публічного репозиторію):
  git init
  git add .
  git commit -m "Implement library CRUD with Flask and SQLite"
  git branch -M main
  git remote add origin https://github.com/vergil-sss/SQLite-CRUD-Chyzhykov.git
  git push -u origin main
Замініть USERNAME/REPOSITORY на свої значення. Для авторизації використайте
власний GitHub. Паролі й токени у файли проєкту не записуйте.
Якщо origin уже існує, перевірте його командою git remote -v.

Звіт: report.html. Відкрийте його в браузері; за потреби Ctrl+P → Зберегти як PDF.
Звіт оформлено: Чижиков Максим, КІ-31. Посилання на репозиторій додано.
Репозиторій: https://github.com/vergil-sss/SQLite-CRUD-Chyzhykov
