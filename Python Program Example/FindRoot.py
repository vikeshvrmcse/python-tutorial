import math

a=int(input("Enter cofficient of a: "))
b=int(input("Enter cofficient of b: "))
c=int(input("Enter cofficient of c: "))

discriminant=b**2-4*a*c

if discriminant>0:
    root1=(-b + math.sqrt(discriminant))/(2*a)
    root2=(-b - math.sqrt(discriminant))/(2*a)
    print(f"Root1: {root1}, Root2: {root2}")
elif discriminant==0:
    root=-b/(2*a)
    print(f"Root : {root}")
else:
    real_part=-b/(2*a)
    imaginary_part=math.sqrt(abs(discriminant)/(2*a))
    print(f"Root1: {real_part} + {imaginary_part}i")
    print(f"Root2: {real_part} - {imaginary_part}i")
    