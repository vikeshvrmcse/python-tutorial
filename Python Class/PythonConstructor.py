from cgi import print_arguments


class Employee:
    def __init__(self,name,age,salary,gender):
        self.name=name
        self.age=age
        self.salary=salary
        self.gender=gender
    def show_employee_details(self):
        print("Employee name is : ",self.name)
        print("Employee age is : ",self.age)
        print("Employee salary is : ",self.salary)
        print("Employee gender is : ",self.gender)
e1=Employee("Vikesh",20,1000000,"male")
e1.show_employee_details()