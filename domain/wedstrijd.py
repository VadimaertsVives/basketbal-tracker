from dataclasses import dataclass
from datetime import date

from domain.tegenstander import Tegenstander


@dataclass
class Wedstrijd:
    id: int
    datum: date
    tegenstander: Tegenstander
    punten: int
    assists: int
    rebounds: int
    
    def __str__(self):
        return (f"{self.datum.strftime('%d/%m/%Y')} tegen {self.tegenstander.naam}: "
                f"{self.punten} punten, {self.assists} assists, {self.rebounds} rebounds")
    