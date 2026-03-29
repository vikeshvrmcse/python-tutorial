print("Dictionary in Python : Dictionary is an unordered collection of key value pairs enclosed with{}")
print("Dictionary is mutable")
d1={"Apple":10,"Mango":20,"Banana":30}
print(d1)
print(type(d1))
print(d1.keys())
print(d1.values())
d1["Temarind"]=40
print(d1)
d1["Apple"]=100 #Modifieng a dictionary
print(d1)
d2={"Pear":30,"Lichi":50,"Carate":60}
d3=d1.update(d2)
print(d2)
print(d1)
d4=d1.pop("Apple")
print(d1)