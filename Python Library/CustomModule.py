class Corona:
    def __init__(self):
        print("Corona")
    def show(self,val):
        print(val)
    def stringManipulation(self, str1="Maths", str2="Physics"):
        self.str3=str1[::-1]+" "+str2[:]
        return self.str3
def name(var):
    print(var)
def listProgram(li=[1,2,3,4,5,6]):
    print(list(map(lambda x:x**2,li)))