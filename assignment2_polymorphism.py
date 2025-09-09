# Assignment 2: Polymorphism with Vehicles

class Vehicle:
    def move(self):
        print("Vehicle is moving...")

class Car(Vehicle):
    def move(self):
        print("🚗 Driving on the road...")

class Plane(Vehicle):
    def move(self):
        print("✈️ Flying in the sky...")

class Boat(Vehicle):
    def move(self):
        print("🚤 Sailing on the water...")

# --- Testing Assignment 2 ---
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    v.move()
