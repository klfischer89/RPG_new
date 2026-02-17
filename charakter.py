class Charakter:

    def __init__ (self, name, leben, angriffskraft):
        self.name = name
        self.leben = leben
        self.angriffskraft = angriffskraft
        self.erfahrungspunkte = 0

    def angreifen(self, charakter):
        charakter.leben -= self.angriffskraft

    def ist_am_leben(self):
        return self.leben > 0
    
    

                   