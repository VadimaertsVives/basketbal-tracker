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


def toon_gemiddeldes():
    wedstrijden = database.haal_wedstrijden()
    if not wedstrijden:
        print("Nog geen wedstrijden.")
        return

    punten, assists, rebounds = wedstrijd_service.bereken_gemiddeldes(wedstrijden)
    print(f"\nTotaal ({len(wedstrijden)} wedstrijden): {punten:.1f} punten, "
          f"{assists:.1f} assists, {rebounds:.1f} rebounds")

    groepen = wedstrijd_service.groepeer_per_tegenstander(wedstrijden)
    for naam, lijst in groepen.items():
        punten, assists, rebounds = wedstrijd_service.bereken_gemiddeldes(lijst)
        print(f"  {naam} ({len(lijst)}x): {punten:.1f} punten, "
              f"{assists:.1f} assists, {rebounds:.1f} rebounds")


def aanpassen():
    wedstrijden = database.haal_wedstrijden()
    if not wedstrijden:
        print("Nog geen wedstrijden.")
        return

    for nummer, w in enumerate(wedstrijden, start=1):
        print(f"{nummer}. {w}")
    keuze = vraag_getal("Nummer om aan te passen (0 = annuleren): ")
    if keuze < 1 or keuze > len(wedstrijden):
        print("Niets aangepast.")
        return

    w = wedstrijden[keuze - 1]
    print("Druk op Enter om de oude waarde te houden.")
    w.datum = vraag_datum(f"Datum [{w.datum.strftime('%d/%m/%Y')}]: ", w.datum)
    naam = vraag_tekst(f"Tegenstander [{w.tegenstander.naam}]: ", w.tegenstander.naam)
    w.tegenstander = wedstrijd_service.geef_tegenstander(naam)
    w.punten = vraag_getal(f"Punten [{w.punten}]: ", str(w.punten))
    w.assists = vraag_getal(f"Assists [{w.assists}]: ", str(w.assists))
    w.rebounds = vraag_getal(f"Rebounds [{w.rebounds}]: ", str(w.rebounds))
    database.wijzig_wedstrijd(w)
    print(f"Aangepast: {w}")


def exporteren():
    bestand = wedstrijd_service.exporteer_csv()
    print(f"Rapport opgeslagen in {bestand}")


def start():
    while True:
        print("\n=== Basket Tracker ===")
        print("1. Wedstrijd toevoegen")
        print("2. Gemiddeldes tonen")
        print("3. Wedstrijd aanpassen")
        print("4. Exporteren naar CSV")
        print("0. Stoppen")
        keuze = input("Keuze: ").strip()

        try:
            if keuze == "1":
                toevoegen()
            elif keuze == "2":
                toon_gemiddeldes()
            elif keuze == "3":
                aanpassen()
            elif keuze == "4":
                exporteren()
            elif keuze == "0":
                break
            else:
                print("Ongeldige keuze.")
        except sqlite3.Error as e:
            print(f"Database fout: {e}")
        except PermissionError:
            print("Sluit eerst het CSV-bestand in Excel.")

