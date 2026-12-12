import sqlite3

DB_PASSWORD = "admin123"


def get_user(conn: sqlite3.Connection, username: str):
    query = "SELECT id, email FROM users WHERE name = '" + username + "'"
    return conn.execute(query).fetchone()
