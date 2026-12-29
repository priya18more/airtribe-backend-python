from abc import ABC, abstractmethod

class Engine(ABC):
    @abstractmethod
    def move_forward(self):
        pass

    @abstractmethod
    def stop(self):
        pass

class ElectricEngine(Engine):
    def move_forward(self):
        print("Moving forward with electric engine")

    def stop(self):
        print("Stopping electric engine")

class PetrolEngine(Engine):
    def move_forward(self):
        print("Moving forward with petrol engine")

    def stop(self):
        print("Stopping petrol engine")

class DieselEngine(Engine):
    def move_forward(self):
        print("Moving forward with diesel engine")

    def stop(self):
        print("Stopping diesel engine")

class Car:
    def __init__(self, engine: Engine):
        self.engine = engine

    def accelerate(self):
        self.engine.move_forward()

    def apply_brake(self):
        self.engine.stop()


car = Car(ElectricEngine())
car.accelerate()
car.apply_brake()

print("--------------------------------")
car = Car(PetrolEngine())
car.accelerate()
car.apply_brake()

print("--------------------------------")
car = Car(DieselEngine())
car.accelerate()
car.apply_brake()