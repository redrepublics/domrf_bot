import sqlite3

from datetime import datetime

DB = "vacancies.db"


def connect():
    return sqlite3.connect(DB)


def init_db():
    conn = connect()

    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS vacancies(

        id TEXT PRIMARY KEY,

        title TEXT,

        url TEXT,

        created TEXT

    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS status(

        key TEXT PRIMARY KEY,

        value TEXT

    )
    """)

    conn.commit()

    conn.close()


def vacancy_exists(vacancy_id):
    conn = connect()

    cur = conn.cursor()

    cur.execute(
        """
        SELECT id
        FROM vacancies
        WHERE id=?
        """,
        (vacancy_id,)
    )

    result = cur.fetchone()

    conn.close()

    return result is not None


def save_vacancy(vacancy):
    conn = connect()

    cur = conn.cursor()

    cur.execute(
        """
        INSERT OR IGNORE INTO vacancies
        VALUES(?,?,?,?)
        """,

        (
            vacancy["id"],
            vacancy["title"],
            vacancy["url"],
            datetime.now().strftime(
                "%d.%m.%Y %H:%M"
            )
        )
    )

    conn.commit()

    conn.close()


def count_vacancies():
    conn = connect()

    cur = conn.cursor()

    cur.execute(
        "SELECT COUNT(*) FROM vacancies"
    )

    result = cur.fetchone()[0]

    conn.close()

    return result


def get_last_vacancies(limit=5):
    conn = connect()

    cur = conn.cursor()

    cur.execute(
        """
        SELECT title, url, created
        FROM vacancies
        ORDER BY rowid DESC
        LIMIT ?
        """,
        (limit,)
    )

    rows = cur.fetchall()

    conn.close()

    result = []

    for row in rows:
        result.append({

            "title": row[0],

            "url": row[1],

            "created": row[2]

        })

    return result


def set_status(key, value):
    conn = connect()

    cur = conn.cursor()

    cur.execute(
        """
        INSERT OR REPLACE INTO status
        VALUES(?,?)
        """,

        (
            key,
            value
        )
    )

    conn.commit()

    conn.close()


def get_status(key):
    conn = connect()

    cur = conn.cursor()

    cur.execute(
        """
        SELECT value
        FROM status
        WHERE key=?
        """,

        (key,)
    )

    result = cur.fetchone()

    conn.close()

    if result:
        return result[0]

    return "нет данных"
