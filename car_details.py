#create class engine(__power) and wheels(__size). derive a class car(moodel) from engine and wheels. display details of the car using method overriding

class Engine:
    def __init__(self, power):
        self.__power = power

    def display(self):
        print(f"Engine Power: {self.__power} HP")


class Wheels:
    def __init__(self, size):
        self.__size = size

    def display(self):
        print(f"Wheel Size: {self.__size} inches")


class Car(Engine, Wheels):
    def __init__(self, model, power, size):
        Engine.__init__(self, power)
        Wheels.__init__(self, size)
        self.model = model

    def display(self):
        print(f"Car Model: {self.model}")
        Engine.display(self)
        Wheels.display(self)


c1 = Car("verna sx", 1020, 19)
c1.display()
