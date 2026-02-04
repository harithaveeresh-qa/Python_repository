class car:
    wheels=4 
    def __init__(self,brand,model): # used to create object
        self.brand=brand
        self.model=model
    def display(self):
        print(f"{self.brand},{self.model} had {self.wheels} wheels")

my_car=car("Toyota","Corolla")
my_car.display()
    