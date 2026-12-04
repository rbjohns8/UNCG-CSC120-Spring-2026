class PartyAnimal:
    def __init__(self, nam):
        self.x = 0
        self.name = nam
        print(self.name, "has arrived!")

    def party(self):
        self.x = self.x + 1
        print(self.name, "party count", self.x)

# Main Program
p1 = PartyAnimal("Sally")
p1.party()
p2 = PartyAnimal("Jim")
p2.party()
p1.party()
