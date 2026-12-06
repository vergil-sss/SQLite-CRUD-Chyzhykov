"""Інтеграційні тести використовують окрему тимчасову базу."""
import tempfile
import unittest
from contextlib import closing
from pathlib import Path
import database_connector as db

class CRUDTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.old_path = db.DB_PATH
        db.DB_PATH = Path(self.temp.name) / 'test.db'
        from app import app
        db.create_db_table()
        app.config['TESTING'] = True
        self.client = app.test_client()
        self.client.get('/')
        with self.client.session_transaction() as session:
            self.token = session['csrf_token']

    def tearDown(self):
        db.DB_PATH = self.old_path
        self.temp.cleanup()

    def form(self, **changes):
        data = dict(title='Лісова пісня', author='Леся Українка', year='1911',
                    genre='Драма', status='available', csrf_token=self.token)
        data.update(changes)
        return data

    def test_full_crud_and_persistence(self):
        self.assertEqual(self.client.post('/add', data=self.form()).status_code, 302)
        book = db.get_all_items()[0]
        item_id = book['id']
        self.assertEqual(db.get_item_by_id(item_id)['author'], 'Леся Українка')
        self.assertIn('Лісова пісня', self.client.get('/').get_data(as_text=True))
        self.assertEqual(self.client.get(f'/edit/{item_id}').status_code, 200)
        self.assertEqual(self.client.post(f'/edit/{item_id}', data=self.form(status='borrowed')).status_code, 302)
        with closing(db.create_connection()) as connection:
            self.assertEqual(connection.execute('SELECT status FROM books WHERE id=?', (item_id,)).fetchone()[0], 'borrowed')
        self.assertEqual(self.client.post(f'/delete/{item_id}', data={'csrf_token': self.token}).status_code, 302)
        self.assertIsNone(db.get_item_by_id(item_id))

    def test_validation_and_missing_records(self):
        for changes in ({'title': ' '}, {'year': 'abc'}, {'year': '0'}, {'status': 'wrong'}):
            self.assertEqual(self.client.post('/add', data=self.form(**changes)).status_code, 400)
        self.assertEqual(len(db.get_all_items()), 0)
        self.assertEqual(self.client.get('/edit/999').status_code, 404)
        self.assertEqual(self.client.post('/delete/999', data={'csrf_token': self.token}).status_code, 404)
        self.assertEqual(self.client.get('/delete/999').status_code, 405)
        self.assertEqual(self.client.post('/add', data={'title': 'test'}).status_code, 400)

    def test_parameterized_sql_and_html_escaping(self):
        title = "<script>alert(1)</script>'; DROP TABLE books; --"
        self.client.post('/add', data=self.form(title=title))
        self.assertEqual(db.get_all_items()[0]['title'], title)
        page = self.client.get('/').get_data(as_text=True)
        self.assertNotIn('<script>alert(1)</script>', page)
        self.assertIn('&lt;script&gt;', page)

if __name__ == '__main__':
    unittest.main(verbosity=2)
