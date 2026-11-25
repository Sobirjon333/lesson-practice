class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
        self._fuel = 0 

    @property
    def fuel(self):
        return self._fuel

    @fuel.setter
    def fuel(self, amount):
        if amount < 0:
            self._fuel = 0
        else:
            self._fuel = amount

    def add_fuel(self, amount):
        self.fuel += amount
        print(f"Added {amount} liters. Total fuel: {self.fuel} liters.")

    def drive(self, distance):
        fuel_needed = distance * 0.1

        if self.fuel >= fuel_needed:
            self.fuel -= fuel_needed
            print(f"You drove {distance} km. Fuel left: {self.fuel} liters.")
        else:
            print("Not enough fuel. Add more fuel t0 67.")

    def info(self):
        print(f"Car brand: {self.brand}")
        print(f"Model: {self.model}")
        print(f"Fuel: {self.fuel} liters.")


acc = Car("Nexia", 2)

fuel_amount = int(input("How many liters do you want to add? "))
acc.add_fuel(fuel_amount)

distance = int(input("How many km do you want to drive? "))
acc.drive(distance)

acc.info()