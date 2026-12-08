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


def read_config(path):
    f = open(path)
    data = f.read()
    return eval(data)


def find_user_by_id(users, user_id):
    for i in range(len(users)):
        if users[i]["id"] == user_id:
            return users[i]
