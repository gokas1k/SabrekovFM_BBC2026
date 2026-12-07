import sqlite3
from functions import FUNCTIONS

def init_db():
    conn = sqlite3.connect("gradient.db")
    conn.execute("PRAGMA foreign_keys = ON")
    conn.cursor().execute("""CREATE TABLE IF NOT EXISTS functions (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL UNIQUE)
    """)
    for name in FUNCTIONS:
        conn.cursor().execute(
        "INSERT INTO functions (name) VALUES (?) ON CONFLICT(name) DO NOTHING",
        (name,),
    )

    conn.cursor().execute("""CREATE TABLE IF NOT EXISTS runs (
    id INTEGER PRIMARY KEY,
    function_id INTEGER NOT NULL REFERENCES functions(id),
    x0 REAL NOT NULL,
    step REAL NOT NULL CHECK (step > 0),
    max_iter INTEGER NOT NULL CHECK (max_iter > 0),
    result_x REAL NOT NULL,
    iterations INTEGER NOT NULL CHECK (iterations >= 0),
    status TEXT NOT NULL
    )""")

    conn.commit()
    conn.close()


def save_run(function_name, x0, step, max_iter, result_x, iterations, status):
    conn2 = sqlite3.connect("gradient.db")
    conn2.execute("PRAGMA foreign_keys = ON")

    row = conn2.execute(
    "SELECT id FROM functions WHERE name = ?", (function_name,)
    ).fetchone()

    if row is None:
        conn2.close()
        raise ValueError(f"Функция {function_name} не найдена в базе")

    conn2.execute(
        """INSERT INTO runs
           (function_id, x0, step, max_iter, result_x, iterations, status)
           VALUES (?, ?, ?, ?, ?, ?, ?)""",
        (row[0], x0, step, max_iter, result_x, iterations, status),
    )
    conn2.commit()
    conn2.close()

def load_runs():
    conn3 = sqlite3.connect("gradient.db")
    cursor = conn3.execute("""SELECT f.name, r.x0, r.step, r.max_iter, r.result_x, r.iterations, r.status
    FROM runs AS r
    JOIN functions AS f ON f.id = r.function_id
    ORDER BY r.id DESC""")

    rows = cursor.fetchall()
    conn3.close()
    return rows