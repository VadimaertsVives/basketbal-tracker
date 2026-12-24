import sqlite3
from datetime import date, datetime

from data_layer import database
from service_layer import wedstrijd_service


def vraag_tekst(vraag, standaard=""):
    while True:
        antwoord = input(vraag).strip()
        if antwoord:
            return antwoord
        if standaard:
            return standaard
        print("Dit veld mag niet leeg zijn.")


def vraag_getal(vraag, standaard=""):
    while True:
        antwoord = vraag_tekst(vraag, standaard)
        if antwoord.isnumeric():
            return int(antwoord)
        print("Geef een geheel getal van 0 of meer.")


def vraag_datum(vraag, standaard):
    while True:
        antwoord = input(vraag).strip()
        if not antwoord:
            return standaard
        try:
            return datetime.strptime(antwoord, "%d/%m/%Y").date()
        except ValueError:
            print("Gebruik dd/mm/jjjj, bv. 14/11/2026.")


def toevoegen():
    datum = vraag_datum("Datum (dd/mm/jjjj, Enter = vandaag): ", date.today())
    naam = vraag_tekst("Tegenstander: ")
    punten = vraag_getal("Punten: ")
    assists = vraag_getal("Assists: ")
    rebounds = vraag_getal("Rebounds: ")
    wedstrijd_service.nieuwe_wedstrijd(datum, naam, punten, assists, rebounds)
    print("Wedstrijd opgeslagen.")


def start():
    while True:
        print("\n=== Basket Tracker ===")
        print("1. Wedstrijd toevoegen")
        print("0. Stoppen")
        keuze = input("Keuze: ").strip()

        try:
            if keuze == "1":
                toevoegen()
            elif keuze == "0":
                break
            else:
                print("Ongeldige keuze.")
        except sqlite3.Error as e:
            print(f"Database fout: {e}")