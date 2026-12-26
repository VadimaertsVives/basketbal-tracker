# Basketbal Tracker

## Doel van de applicatie

Basket-Tracker is een command line applicatie om mijn statestieken van 
mijn basketmatchen bij te houden. Ik kan mijn punten, assisten en rebounds 
zien en tegen welke ploeg het was. Na een wedstrijd geef ik mijn punten, 
assisten en rebounds in. Zo kan ik mijn gemiddeldes bekijken, in totaal en 
per tegenstander.


## Gerealiseerde functionaliteiten

Bij het opstarten verschijnt een menu:

1. **Wedstrijd toevoegen:** datum, tegenstander, punten, assists en
   rebounds. Druk op Enter bij de datum om vandaag te kiezen. Een nieuwe
   tegenstander wordt automatisch toegevoegd.
2. **Gemiddeldes tonen:** het totale gemiddelde en het gemiddelde per
   tegenstander.
3. **Wedstrijd aanpassen:** kies een wedstrijd uit de lijst. Met Enter
   behoud je de oude waarde.
4. **Exporteren naar CSV:** maakt `wedstrijden.csv` met alle wedstrijden,
   te openen in Excel.
0. **Stoppen**

De invoer wordt gecontroleerd: getallen moeten 0 of meer zijn en een
datum moet de vorm dd/mm/jjjj hebben.


## Installatie

Je hebt Python 3 en Git nodig. Er zijn geen externe packages nodig,
daarom is `requirements.txt` leeg.

1. Clone de repository:
   `git clone https://github.com/VadimaertsVives/basketbal-tracker.git`
2. Ga naar de map: `cd basketbal-tracker`
3. Maak een virtuele omgeving: `python -m venv venv`
4. Activeer ze: `venv\Scripts\activate`
   (Mac/Linux: `source venv/bin/activate`)
5. Installeer de vereisten: `pip install -r requirements.txt`
6. Kopieer `settings_voorbeeld.py` naar `settings.py`
7. Start de applicatie: `python main.py`

## Instellingenbestand

De instellingen staan in `settings.py`. Dat bestand zit niet in Git.
`settings_voorbeeld.py` toont de opbouw.

- `PROJECTMAP`: de map van het project
- `DB_PAD`: de locatie van de SQLite-database
- `RAPPORT_MAP`: de map waarin het CSV-rapport komt

## Databasestructuur

- **tegenstanders**: id, naam
- **wedstrijden**: id, datum, tegenstander_id, punten, assists, rebounds


### Voorbeelddatabase

Plaats `voorbeeld.db` in de map `data` en wijzig in `settings.py`:
