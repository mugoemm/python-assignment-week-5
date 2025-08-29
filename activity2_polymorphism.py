# Parent class: Vehicle
class Vehicle:
    def __init__(self, name):
        self.name = name

    # Generic move method
    def move(self):
        print(f"{self.name} is moving...")


# Child class: Car
class Car(Vehicle):
    def move(self):
        print(f"{self.name} is driving on the road")


# Child class: Plane
class Plane(Vehicle):
    def move(self):
        print(f"{self.name} is flying in the sky")


# Child class: Boat
class Boat(Vehicle):
    def move(self):
        print(f"{self.name} is sailing on water")


# Example usage
my_car = Car("Toyota Corolla")
my_plane = Plane("Boeing 747")
my_boat = Boat("Sailor 2000")

# Demonstrating polymorphism
vehicles = [my_car, my_plane, my_boat]

for v in vehicles:
    v.move()

