class Vehicle:
    def __init__(self, brand):
        self.brand = brand
        self.speed = 0

    def accelerate(self):
        self.speed = self.speed + 10
        print(f"{self.brand} is going {self.speed} mph.")

# ElectricCar inherits from Vehicle 
class ElectricCar(Vehicle): 
    def charge(self):
        print(f"The {self.brand} is now charging its battery.")
