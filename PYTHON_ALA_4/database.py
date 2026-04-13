import sqlite3

def connect():
    conn = sqlite3.connect("planner.db")
    cur = conn.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        subject TEXT,
        date TEXT,
        status TEXT
    )
    """)
    conn.commit()
    conn.close()

def insert(title, subject, date, status):
    conn = sqlite3.connect("planner.db")
    cur = conn.cursor()
    cur.execute("INSERT INTO tasks VALUES (NULL, ?, ?, ?, ?)", (title, subject, date, status))
    conn.commit()
    conn.close()

def view():
    conn = sqlite3.connect("planner.db")
    cur = conn.cursor()
    cur.execute("SELECT * FROM tasks")
    rows = cur.fetchall()
    conn.close()
    return rows

def delete(id):
    conn = sqlite3.connect("planner.db")
    cur = conn.cursor()
    cur.execute("DELETE FROM tasks WHERE id=?", (id,))
    conn.commit()
    conn.close()

def update(id, title, subject, date, status):
    conn = sqlite3.connect("planner.db")
    cur = conn.cursor()
    cur.execute("UPDATE tasks SET title=?, subject=?, date=?, status=? WHERE id=?",
                (title, subject, date, status, id))
    conn.commit()
    conn.close()

connect()