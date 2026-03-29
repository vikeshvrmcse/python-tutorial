class Parent1:
    def assign_string_one(self,str1):
        self.str1=str1
    def show_string_one(self):
        print("This is string no : ",self.str1)
        return self.str1

class Parent2:
    def assign_string_two(self,str2):
        self.str2=str2
    def show_string_two(self):
        print("This is string no : ",self.str2)
        return self.str2


class Child(Parent1,Parent2):
    def assign_string_three(self,str3):
        self.str3=str3
    def show_string_three(self):
        print("This is string no : ",self.str3)
        return self.str3

c1=Child()
c1.assign_string_one("one")
c1.assign_string_two("two")
c1.assign_string_three("three")
c1.show_string_one()
c1.show_string_two()
c1.show_string_three()