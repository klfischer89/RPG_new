from held import Held
from monster import Monster
import random

# ANSI-Farb-Codes
RED = "\033[31m"
GREEN = "\033[32m"
RESET = "\033[0m"

seperator = "-------------------------------------------------------"

def erstelleKontrahenten():

    kontrahentenListe = []

    held = Held("Aragorn", 100, random.randint(1,100))
    monster1 = Monster("Gollum", 100, random.randint(1,100))
    monster2 = Monster("Sauron", 100, random.randint(1,100))

    kontrahentenListe.append(held)
    kontrahentenListe.append(monster1)
    kontrahentenListe.append(monster2)

    print(seperator)
    for kontrahent in kontrahentenListe:
        print(f"{kontrahent.name} macht {kontrahent.angriffskraft} Schaden!")
    print(seperator)

    return kontrahentenListe

def kampf(kontrahentenListe):

    # identifiziere den Helden unserer Geschichte
    for kontrahent in kontrahentenListe:
         if type(kontrahent) == Held:
            held = kontrahent
            kontrahentenListe.remove(held)

    # bekämpfe alle Kontrahenten nach einander oder gehe unter         
    while len(kontrahentenListe) > 0:
        for kontrahent in kontrahentenListe:

            # so lange unser Held lebt, kämpft er tapfer
            if held.ist_am_leben():
                held.angreifen(kontrahent)
                print(GREEN + f"{held.name} greift {kontrahent.name} an! {kontrahent.name} hat noch {kontrahent.leben} Leben übrig." + RESET)

                # die Bösewichte setzen sich zur wehr, unser Held kann sich heilen so lange er Heiltränke hat um nicht unter zu gehen
                if kontrahent.ist_am_leben():
                    kontrahent.angreifen(held)
                    print(RED + f"{kontrahent.name} greift {held.name} an! {held.name} hat noch {held.leben} Leben übrig." + RESET)
                    held.heilen()

                #unser Held besiegt seine Kontrahenten und wird mächtiger    
                else:
                    kontrahentenListe.remove(kontrahent)
                    print(seperator)
                    print(f"{kontrahent.name} wurde besiegt!")
                    held.erfahrung_sammeln(5)
                    break

            # unser Held war unterlegen, seine Geschichte endet hier    
            else:
                print(seperator)
                print(f"{held.name} wurde besiegt")
                kontrahentenListe.clear()
                break
    
    
kampf(erstelleKontrahenten())
