from party import PartyAnimal

class VideoGameFan(PartyAnimal):
    def __init__(self, nam):
        super().__init__(nam)
        self.level = 1
    
    def level_up(self):
        self.level = self.level + 1
        print(self.name,'leveled up to level', self.level)
        self.party()
