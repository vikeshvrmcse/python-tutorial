class Vehicle:
    def __init__(self,mileage,cost):
        self.mileage=mileage
        self.cost=cost
    def show_vehicle_details(self):
        print("Vehicle mileage : ",self.mileage)
        print("Vehicle cost : ",self.cost)
        print("I ame a vehicle")
v1=Vehicle(200,500)
v1.show_vehicle_details()
class Car(Vehicle):
    def show_car_details(self):
        print("I am a car")
c1=Car(500,1000)
c1.show_vehicle_details()
c1.show_car_details()