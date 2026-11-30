# class Transport:
#     def __init__(self, name, speed):
#         self.name = name
#         self.speed = speed

#     def move(self):
#         print(f"{self.name} is moving")

#     def info(self):
#         print(f"Transport: {self.name}, Speed: {self.speed} km/h.")

#     def __str__(self):
#         return f"{self.name} — {self.speed} km/h"


# class Car(Transport):
#     def move(self):
#         print(f"Drive {self.name} on the road")


# class Bicycle(Transport):
#     def move(self):
#         print(f"Ride {self.name} on the road")


# class Plane(Transport):
#     def __init__(self, name, speed, altitude):
#         super().__init__(name, speed)
#         self.altitude = altitude

#     def move(self):
#         print(f"Fly {self.name} at an altitude of {self.altitude} meters")

#     def info(self):
#         print(
#             f"Transport: {self.name}, Speed: {self.speed} km/h, "
#             f"Altitude: {self.altitude} meters."
#         )


# class ElectricCar(Car):
#     def __init__(self, name, speed, battery_charge):
#         super().__init__(name, speed)
#         self.battery_charge = battery_charge

#     def move(self):
#         super().move()
#         print(f"Battery charge: {self.battery_charge}%")


# car = Car("Toyota", 180)
# bicycle = Bicycle("Trek", 25)
# plane = Plane("Boeing 747", 900, 11000)
# electric_car = ElectricCar("Tesla", 250, 85)

# transports = [car, bicycle, plane, electric_car]

# for transport in transports:
#     print(transport)
#     transport.info()
#     transport.move()
#     print()


class Account:
    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = balance
    def get_balance(self):
        return self.__balance
    def withdraw(self, amount):
        if amount > 0 :
            print("the amount should be more than 0")
        elif amount > self.__balance:
            print("not enough money")
        else:
            self.__balance -= amount
            print(f"successfully withdrawn {amount}$")
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f" Balance increased by {amount}$")
        else:
            print("The amount should be more than 0.")
    def __str__(self):
        return f"account owner: {self.owner}, balance: {self.__balance}$" \


class SavingsAccount(Account):
    def add_interest(self):
        interest = self.__balance() * 0.05
        self.deposit(interest)
        print(f"interests are added {interest}$")
account = Account("Sobir", 100)    
account.deposit(50)
savings_account = SavingsAccount("Azim", 150)
savings_account.deposit(75)
savings_account.add_interest()
print(account)
print(savings_account)