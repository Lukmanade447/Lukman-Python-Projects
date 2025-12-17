

class Car:
    def __init__(self, make, model, color):
        self.make = make
        self.model = model
        self.color = color

    def start(self):
        print(f"The {self.color} {self.make} {self.model} is starting.")

#Create an object (instance) of the Car Class
my_car = Car("Toyota", "Corolla", "Blue")

#call the start method on the my_car object
my_car.start()