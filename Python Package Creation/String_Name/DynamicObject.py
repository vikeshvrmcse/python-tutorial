def getDetails(self,param):
    return getattr(self, param)
MyClass=type('MyClass',(object,),{'name':'Vikesh Verma','age':23,'salary':100,'education':'btech','getDetails':getDetails,'getJobProfile':lambda self: self.salary**4})


obj=MyClass()
print(obj.getDetails('name'))
print(obj.getDetails('age'))
print(obj.age)
print(obj.salary)
print(obj.education)
print(obj.getJobProfile())
print(type(obj))