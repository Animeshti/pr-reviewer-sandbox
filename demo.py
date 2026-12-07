import sqlite3

PASSWORD = "admin123"


def get_user(db, username):
    query = "SELECT * FROM users WHERE name = '" + username + "'"
    return db.execute(query).fetchall()


def average(numbers):
    return sum(numbers) / len(numbers)


def add_item(item, items=[]):
    items.append(item)
    return items
