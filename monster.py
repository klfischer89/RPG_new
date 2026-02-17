from charakter import Charakter

class Monster(Charakter):
    
    def angreifen(self, held):
        held.leben -= self.angriffskraft