"""Вебзастосунок «Бібліотека книг». Запуск: python app.py."""
import os
import secrets
from flask import Flask, abort, flash, redirect, render_template, request, session, url_for
import database_connector as db

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY') or secrets.token_hex(32)
db.create_db_table()

@app.context_processor
def csrf_context():
    if 'csrf_token' not in session:
        session['csrf_token'] = secrets.token_hex(32)
    return {'csrf_token': session['csrf_token']}

@app.before_request
def check_csrf():
    if request.method == 'POST':
        token = session.get('csrf_token')
        if not token or not secrets.compare_digest(token, request.form.get('csrf_token', '')):
            abort(400, description='Недійсний токен форми. Оновіть сторінку.')

def read_form():
    data = {key: request.form.get(key, '').strip()
            for key in ('title', 'author', 'year', 'genre', 'status')}
    errors = []
    for key, label in (('title', 'Назва'), ('author', 'Автор'), ('genre', 'Жанр')):
        if not data[key] or len(data[key]) > 200:
            errors.append(f'{label}: введіть від 1 до 200 символів.')
    try:
        data['year'] = int(data['year'])
        if not 1 <= data['year'] <= 9999:
            raise ValueError
    except ValueError:
        errors.append('Рік має бути цілим числом від 1 до 9999.')
    if data['status'] not in ('available', 'borrowed'):
        errors.append('Оберіть коректний статус.')
    return data, errors

@app.route('/')
def index():
    return render_template('index.html', books=db.get_all_items())

@app.route('/add', methods=['GET', 'POST'])
def add():
    data = {'status': 'available'}
    errors = []
    if request.method == 'POST':
        data, errors = read_form()
        if not errors:
            db.insert_item(data)
            flash('Книгу додано.')
            return redirect(url_for('index'))
    return render_template('form.html', book=data, errors=errors, editing=False), (400 if errors else 200)

@app.route('/edit/<int:item_id>', methods=['GET', 'POST'])
def edit(item_id):
    data = db.get_item_by_id(item_id)
    if data is None:
        abort(404)
    errors = []
    if request.method == 'POST':
        data, errors = read_form()
        if not errors:
            db.update_item(item_id, data)
            flash('Зміни збережено.')
            return redirect(url_for('index'))
    return render_template('form.html', book=data, errors=errors, editing=True), (400 if errors else 200)

@app.route('/delete/<int:item_id>', methods=['POST'])
def delete(item_id):
    if not db.delete_item(item_id):
        abort(404)
    flash('Книгу видалено.')
    return redirect(url_for('index'))

@app.errorhandler(404)
def not_found(error):
    return render_template('error.html'), 404

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000)
