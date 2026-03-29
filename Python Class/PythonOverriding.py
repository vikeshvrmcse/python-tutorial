class Vehicle:
    def __init__(self,mileage,cost):
        self.mileage=mileage
        self.cost=cost
    def show_vehicle_details(self):
        print("Vehicle mileage : ",self.mileage)
        print("Vehicle cost : ",self.cost)
        print("I ame a vehicle")
class Car(Vehicle):
    def __init__(self, mileage, cost,tyres,hp):
        super().__init__(mileage, cost)
        self.tyres=tyres
        self.hp=hp
    def show_car_details(self):
        print("Numbers of tyres : ",self.tyres)
        print("Number of hp : ",self.hp)
c1=Car(100,1050,4,5)
c1.show_vehicle_details()
c1.show_car_details()