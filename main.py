class BMW:
    def __init__(self, fuel, speed):
        self.fuel = fuel
        self.speed = speed
    def display(self):
        print(f"BMW Fuel: {self.fuel}. BMW Speed: {self.speed}.")
class Ferrari:
    def __init__(self, fuel, speed):
        self.fuel = fuel
        self.speed = speed
    def display1(self):
        print(f"Ferrari Fuel: {self.fuel}. Ferrari Speed: {self.speed}.")
obj1 = BMW("gas", 105)
obj1.display()
obj2 = Ferrari("gas", 200)
obj2.display1()