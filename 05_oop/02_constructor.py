# Program to show constructor with default values
class Car:
    def __init__(self, brand="Unknown", speed=0):
        self.brand = brand
        self.speed = speed

    def show(self):
        print("Brand:", self.brand, ", Speed:", self.speed, "km/h")

car1 = Car("Tesla", 200)
car2 = Car()

car1.show()
car2.show()
