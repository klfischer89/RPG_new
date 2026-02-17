from charakter import Charakter
import random

BLUE = "\033[34m"
YELLOW = "\033[33m"
MAGENTA = "\033[35m" 
RESET = "\033[0m"

class Held(Charakter):
    
    _anzahl_heiltraenke = 3
    _level = 1
    _aufladungen_spezialangriff = 0

    def angreifen(self, monster):
        
        # Spezialangriff ausführen, wenn Aufladungen verfügbar, oder normal angreifen
        if self._aufladungen_spezialangriff > 0:
            self.spezialangriff_kraft = self.angriffskraft + random.randint(10,20)
            monster.leben -= self.spezialangriff_kraft
            print(MAGENTA + f"Spezialangriff mit {self.spezialangriff_kraft} durchgeführt! Ursprüngliche Angriffskraft {self.angriffskraft}." + RESET)
            self._aufladungen_spezialangriff -= 1
        else:    
            monster.leben -= self.angriffskraft

    # Erfahrung sammeln, im Level ausfteigen und den Spezialangriff aufladen
    def erfahrung_sammeln(self, erfahrung):
        self.erfahrungspunkte += erfahrung
        match self.erfahrungspunkte:
            case 5:
                self.level_erhoehen()
                self.spezialangriff_aufladen()
                print(BLUE + f"{self.name} erreicht Level 2!" + RESET)
            case 10:
                self.level_erhoehen()
                self.spezialangriff_aufladen()
                print(BLUE + f"{self.name} erreicht Level 3!" + RESET) 
            case 15:
                self.level_erhoehen()
                self.spezialangriff_aufladen()
                print(BLUE + f"{self.name} hat das Maxlevel erreicht!" + RESET)
            case _:
                print(BLUE + f"{self.name} hat noch nicht genug Erfahrung gesammelt!" + RESET)      

    def level_erhoehen(self):
        self._level += 1

    def spezialangriff_aufladen(self):
        self._aufladungen_spezialangriff += 1    

    # heilen wenn das leben unter 10 sinkt und noch Heiltränke verfügbar sind
    def heilen(self):
        if self.leben < 10 and self._anzahl_heiltraenke > 0:
            self.leben += 100            
            self._anzahl_heiltraenke -= 1
            print(YELLOW + f"{self.name} hat sich geheilt und hat noch, er hat jetzt {self.leben} Leben und noch {self._anzahl_heiltraenke} Heiltränke über!" + RESET)