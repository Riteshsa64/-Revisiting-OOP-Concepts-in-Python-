# Parent Class
class Vehicle:
    def __init__(self, brand, speed):
        self.brand = brand
        self._speed = speed       # encapsulated attribute

    def show_details(self):
        return f"Brand: {self.brand}, Speed: {self._speed} km/h"

# Child Class (Inheritance)
class Car(Vehicle):
    def __init__(self, brand, speed, fuel):
        super().__init__(brand, speed)
        self.fuel = fuel

    def show_details(self):   # Polymorphism (method overriding)
        return f"{super().show_details()}, Fuel: {self.fuel}"

# Object Creation
car1 = Car("BMW", "No Limits", "Petrol")
print(car1.show_details())
