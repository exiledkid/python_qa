import sqlite3
from pathlib import Path

ROOT_DIR = Path(__file__).parent.parent

class DbClient:
    def __init__(self, db_path=ROOT_DIR / 'test_data.db'):
        self.connection = sqlite3.connect(db_path)
        self.connection.row_factory = sqlite3.Row
        self.cursor = self.connection.cursor()
        self.created_post_ids = []

    def create_posts_table(self):
        query = """
        CREATE TABLE IF NOT EXISTS posts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            body TEXT
        )
        """
        self.cursor.execute(query)
        self.connection.commit()

    def add_post(self, title: str, body: str) -> int:

        query = "INSERT INTO posts (title, body) VALUES (?, ?)"
        self.cursor.execute(query, (title, body))
        self.connection.commit()

        post_id = self.cursor.lastrowid
        self.created_post_ids.append(post_id)

        return post_id

    def get_post_by_id(self, post_id: int):

        query = "SELECT id, title, body FROM posts WHERE id = ?"
        self.cursor.execute(query, (post_id,))

        return self.cursor.fetchone()

    def delete_post_by_id(self, post_id: int):
        query = 'DELETE FROM posts where id = ?'

        self.cursor.execute(query, (post_id,))
        self.connection.commit()

    def update_post_title(self, post_id: int, new_title: str):
        query = 'UPDATE posts SET title = ? Where id = ?'

        self.cursor.execute(query, (new_title, post_id))
        self.connection.commit()

    def clear_created_posts(self):
        for post_id in self.created_post_ids:
            self.delete_post_by_id(post_id)

        self.created_post_ids.clear()

    def close(self):
        self.connection.close()


if __name__ == '__main__':
    db = DbClient()
    db.create_posts_table()

    new_id = db.add_post(title="Тестовый заголовок", body="Тестовый текст поста")
    print(f"Запись добавлена! Присвоен ID: {new_id}")

    saved_post = db.get_post_by_id(new_id)
    print(f"Прочитано из базы: {saved_post}")
