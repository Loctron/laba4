import sqlite3
import os


class DatabaseManager:

    def __init__(self):
        self.db_path = os.path.abspath("data/fuzzy.db")
        os.makedirs("data", exist_ok=True)

    def connect(self):
        return sqlite3.connect(self.db_path)

    def execute(self, query, params=()):
        conn = self.connect()
        cur = conn.cursor()
        cur.execute(query, params)
        conn.commit()
        conn.close()

    def fetchall(self, query, params=()):
        conn = self.connect()
        cur = conn.cursor()
        cur.execute(query, params)
        rows = cur.fetchall()
        conn.close()
        return [dict(zip([c[0] for c in cur.description], row)) for row in rows]

    def fetchone(self, query, params=()):
        conn = self.connect()
        cur = conn.cursor()
        cur.execute(query, params)
        row = cur.fetchone()
        conn.close()

        if row is None:
            return None

        return dict(zip([c[0] for c in cur.description], row))