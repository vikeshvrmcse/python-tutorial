from cgi import print_arguments
from traceback import print_tb


print("Set in python : Set is an unodered and unindexed colletion of element enclosed with {}")
print("Duplecates not allowed is Set")
print("Set is mutable")
s1={24,34-1j,45,"Set",'s',45+6j,True,False,3.14}
print(s1)
print(type(s1))
print(s1.add("Vikesh"))
print(s1)
print(s1.remove("Set"))
print(s1)
s2={"Right",56,4.35,8-4j,"Vikesh",True,False}
print(s2)
print(s1.update(s2))
print(s1)
print(s1.update([45,"Tiger",5.3]))
print(s1)
print(s1.union(s2))
print(s1.intersection(s2))