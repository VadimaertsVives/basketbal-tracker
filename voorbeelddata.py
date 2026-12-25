from datetime import date

import settings
from data_layer.database import maak_tabellen
from service_layer.wedstrijd_service import nieuwe_wedstrijd

settings.DB_PAD = settings.PROJECTMAP / "data" / "voorbeeld.db"

if settings.DB_PAD.exists():
    print("De voorbeelddatabase bestaat al.")
else:
    maak_tabellen()
    nieuwe_wedstrijd(date(2026, 10, 3), "HOT Kortrijk Spurs HSE B", 16, 4, 6)
    nieuwe_wedstrijd(date(2026, 10, 17), "Oxaco Boechout HSE A", 8, 7, 3)
    nieuwe_wedstrijd(date(2026, 11, 7), "Antwerp Giants HSE B", 21, 2, 9)
    nieuwe_wedstrijd(date(2026, 11, 28), "Falco Gent HSE A", 15, 5, 5)
    print("Voorbeelddatabase gemaakt.")