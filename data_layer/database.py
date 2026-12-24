import sqlite3
from datetime import datetime

import settings
from domain.tegenstander import Tegenstander
from domain.wedstrijd import Wedstrijd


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
    
def zoek_tegenstander(naam):
    conn = sqlite3.connect(settings.DB_PAD)
    cursor = conn.cursor()
    cursor.execute("SELECT id, naam FROM tegenstanders WHERE lower(naam) = lower(?)",
                   (naam,))
    row = cursor.fetchone()
    conn.close()
    return Tegenstander(*row) if row else None


def voeg_tegenstander_toe(naam):
    conn = sqlite3.connect(settings.DB_PAD)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO tegenstanders (naam) VALUES (?)", (naam,))
    conn.commit()
    conn.close()


def voeg_wedstrijd_toe(datum, tegenstander_id, punten, assists, rebounds):
    conn = sqlite3.connect(settings.DB_PAD)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO wedstrijden (datum, tegenstander_id, punten, assists, rebounds) "
        "VALUES (?, ?, ?, ?, ?)",
        (datum.strftime("%Y-%m-%d"), tegenstander_id, punten, assists, rebounds))
    conn.commit()
    conn.close()