class Pet:
    def __init__(self, n):
        self.name = n
        self.hunger = 5

    def eat(self):
        self.hunger = self.hunger - 1
        print(self.name, "is eating...")
