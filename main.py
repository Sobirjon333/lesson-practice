class Transport:
    def __init__(self, name, speed):
        self.name = name
        self.speed = speed

    def move(self):
        print(f"{self.name} is moving")

    def info(self):
        print(f"Transport: {self.name}, Speed: {self.speed} km/h.")

    def __str__(self):
        return f"{self.name} — {self.speed} km/h"


class Car(Transport):
    def move(self):
        print(f"Drive {self.name} on the road")


class Bicycle(Transport):
    def move(self):
        print(f"Ride {self.name} on the road")


class Plane(Transport):
    def __init__(self, name, speed, altitude):
        super().__init__(name, speed)
        self.altitude = altitude

    def move(self):
        print(f"Fly {self.name} at an altitude of {self.altitude} meters")

    def info(self):
        print(
            f"Transport: {self.name}, Speed: {self.speed} km/h, "
            f"Altitude: {self.altitude} meters."
        )


class ElectricCar(Car):
    def __init__(self, name, speed, battery_charge):
        super().__init__(name, speed)
        self.battery_charge = battery_charge

    def move(self):
        super().move()
        print(f"Battery charge: {self.battery_charge}%")


car = Car("Toyota", 180)
bicycle = Bicycle("Trek", 25)
plane = Plane("Boeing 747", 900, 11000)
electric_car = ElectricCar("Tesla", 250, 85)

transports = [car, bicycle, plane, electric_car]

for transport in transports:
    print(transport)
    transport.info()
    transport.move()
    print()