class Car:
    def __init__(self, type):
        self.type = type

    @staticmethod
    def start():
        print("Car started")

    @staticmethod
    def stop():
        print("Car stopped")

class Toyota(Car):
    def __init__(self, name, type):
        self.name = name
        super().__init__(type)

car1 = Toyota("Corolla", "Electric")
print(car1.name)  # Output: Corolla
print(car1.type)  # Output: Electric