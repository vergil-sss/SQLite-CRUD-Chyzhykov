"""Модуль доступу до SQLite: підключення, ініціалізація та CRUD."""
import sqlite3
from contextlib import closing
from pathlib import Path

DB_PATH = Path(__file__).resolve().with_name("data.db")
SCHEMA = """
CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL CHECK(length(trim(title)) > 0),
    author TEXT NOT NULL CHECK(length(trim(author)) > 0),
    year INTEGER NOT NULL CHECK(year BETWEEN 1 AND 9999),
    genre TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'available'
        CHECK(status IN ('available', 'borrowed'))
);
"""

def create_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection

def create_db_table():
    with closing(create_connection()) as connection, connection:
        connection.execute(SCHEMA)

def insert_item(data):
    with closing(create_connection()) as connection, connection:
        cursor = connection.execute(
            "INSERT INTO books (title, author, year, genre, status) VALUES (?, ?, ?, ?, ?)",
            (data['title'], data['author'], data['year'], data['genre'], data['status']))
        return cursor.lastrowid

def get_all_items():
    with closing(create_connection()) as connection:
        return connection.execute("SELECT * FROM books ORDER BY id DESC").fetchall()

def get_item_by_id(item_id):
    with closing(create_connection()) as connection:
        return connection.execute("SELECT * FROM books WHERE id = ?", (item_id,)).fetchone()

def update_item(item_id, new_data):
    with closing(create_connection()) as connection, connection:
        cursor = connection.execute(
            "UPDATE books SET title = ?, author = ?, year = ?, genre = ?, status = ? WHERE id = ?",
            (new_data['title'], new_data['author'], new_data['year'],
             new_data['genre'], new_data['status'], item_id))
        return cursor.rowcount

def delete_item(item_id):
    with closing(create_connection()) as connection, connection:
        cursor = connection.execute("DELETE FROM books WHERE id = ?", (item_id,))
        return cursor.rowcount
