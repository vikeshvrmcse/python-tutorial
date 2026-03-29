class Parent:
    def assign_name(self,name):
        self.name=name
    def show_name(self):
        return self.name

class Child(Parent):
    def assign_age(self,age):
        self.age=age
    def show_age(self):
        return self.age
        
class GrandChild(Child):
    def assign_gender(self,gender):
        self.gender=gender
    def show_gender(self):
        return self.gender

GC= GrandChild()
GC.assign_name("Ramprasad Verma")
GC.assign_age("80")
GC.assign_gender("male")
print(GC.show_name())
print(GC.show_age())
print(GC.show_gender())