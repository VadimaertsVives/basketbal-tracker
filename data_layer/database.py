import sqlite3

import settings


def maak_tabellen():
    settings.DB_PAD.parent.mkdir(exist_ok=True)
    conn = sqlite3.connect(settings.DB_PAD)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tegenstanders (
            id INTEGER PRIMARY KEY,
            naam TEXT NOT NULL
        )""")
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS wedstrijden (
            id INTEGER PRIMARY KEY,
            datum TEXT NOT NULL,
            tegenstander_id INTEGER NOT NULL REFERENCES tegenstanders(id),
            punten INTEGER NOT NULL,
            assists INTEGER NOT NULL,
            rebounds INTEGER NOT NULL
        )""")
    conn.commit()
    conn.close()