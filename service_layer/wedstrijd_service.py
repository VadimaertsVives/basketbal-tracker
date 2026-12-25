import csv

import settings
from data_layer import database

def geef_tegenstander(naam):
    tegenstander = database.zoek_tegenstander(naam)
    if tegenstander is None:
        database.voeg_tegenstander_toe(naam)
        tegenstander = database.zoek_tegenstander(naam)
    return tegenstander


def nieuwe_wedstrijd(datum, naam, punten, assists, rebounds):
    tegenstander = geef_tegenstander(naam)
    database.voeg_wedstrijd_toe(datum, tegenstander.id, punten, assists, rebounds)


def bereken_gemiddeldes(wedstrijden):
    aantal = len(wedstrijden)
    punten = sum([w.punten for w in wedstrijden]) / aantal
    assists = sum([w.assists for w in wedstrijden]) / aantal
    rebounds = sum([w.rebounds for w in wedstrijden]) / aantal
    return punten, assists, rebounds


def groepeer_per_tegenstander(wedstrijden):
    groepen = {}
    for w in wedstrijden:
        naam = w.tegenstander.naam
        if naam not in groepen:
            groepen[naam] = []
        groepen[naam].append(w)
    return groepen


def exporteer_csv():
    settings.RAPPORT_MAP.mkdir(exist_ok=True)
    bestand = settings.RAPPORT_MAP / "wedstrijden.csv"
    with open(bestand, "w", newline="") as f:
        writer = csv.writer(f, delimiter=";")
        writer.writerow(["datum", "tegenstander", "punten", "assists", "rebounds"])
        for w in database.haal_wedstrijden():
            writer.writerow([w.datum.strftime("%d/%m/%Y"), w.tegenstander.naam,
                             w.punten, w.assists, w.rebounds])
    return bestand