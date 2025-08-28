# Assignment 1:
class Device:
    def __init__(self, brand, model, storage):
        self.brand = brand
        self.model = model
        self.storage = storage

    def charge(self):
        print(f"{self.brand} is charging...")


# Inheritance 
class Smartphone(Device):
    pass



dev1 = Device("Samsung", "Tablet", 64)
dev1.charge()

phone1=Smartphone("iphone","15 pro", 256)
print(phone1.brand)

#  Activity 2: Polymorphism
class Vehicle():
    def move(self):
        print("The vehicle is moving")

class Car(Vehicle):
    def move(self):
        print("The car is driving")

class Plane(Vehicle):
    def move(self):
        print("The plane is flying")

class Bike(Vehicle):
    print("The bike is cycling")

for vehicle in [Car(), Plane(), Bike()]:
    vehicle.move()