class PetrolEngine:
    def start(self):print("Petrol Engine")

class ElectricEngine:
    def start(self):print("Electric Engine")

class Car:
    def __init__(self,engine):
        self.engine = engine


obj1 = Car(PetrolEngine())
obj2 = Car(ElectricEngine())

obj1.engine.start()
obj2.engine.start()