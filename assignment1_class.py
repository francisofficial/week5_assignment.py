# Assignment 1: Smartphone Class Example

class Smartphone:
    def __init__(self, brand, model, battery_level=100):
        """Initialize smartphone with brand, model, and battery level."""
        self.brand = brand
        self.model = model
        self.battery_level = battery_level

    def make_call(self, number):
        if self.battery_level > 0:
            print(f"{self.brand} {self.model} is calling {number}...")
            self.battery_level -= 10
        else:
            print("Battery is dead! Please charge your phone.")

    def charge(self, amount):
        self.battery_level = min(100, self.battery_level + amount)
        print(f"Charging... Battery is now {self.battery_level}%.")

    def show_details(self):
        print(f"📱 {self.brand} {self.model} - Battery: {self.battery_level}%")


# Inheritance Example
class SmartphonePro(Smartphone):
    def __init__(self, brand, model, battery_level=100, stylus=False):
        super().__init__(brand, model, battery_level)
        self.stylus = stylus

    def use_stylus(self):
        if self.stylus:
            print(f"{self.brand} {self.model} is using the stylus ✍️")
        else:
            print(f"{self.brand} {self.model} does not support a stylus.")

    # Polymorphism Example (method overriding)
    def show_details(self):
        print(f"📱 {self.brand} {self.model} (Pro) - Battery: {self.battery_level}%")


# --- Testing Assignment 1 ---
phone1 = Smartphone("Samsung", "Galaxy S22")
phone1.show_details()
phone1.make_call("123456789")
phone1.charge(20)

print()

phone2 = SmartphonePro("Apple", "iPhone 14 Pro", stylus=True)
phone2.show_details()
phone2.use_stylus()
