class Vehicle:
    def move(self):
        pass

class Car(Vehicle):
    def move(self):
        print("Hi I'm a 🚗, and I move by Driving.")

class Plane(Vehicle):
    def move(self):
        print("Hi I'm a ✈️, and I move by Flying.")

class Boat(Vehicle):
    def move(self):
        print("Hi I'm a 🚤, and I move by Sailing ")

class Bicycle(Vehicle):
    def move(self):
        print("Hi I'm a 🚴‍♀️, and I move by Pedaling.")

vehicles = [Car(), Plane(), Boat(), Bicycle()]

for vehicle in vehicles:
    vehicle.move()
