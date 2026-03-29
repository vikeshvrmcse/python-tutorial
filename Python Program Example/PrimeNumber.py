value=int(input("Enter number: "))
flag=False
if value==1:
    print(f"{value} is not a prime number")
elif value>1:
    for i in range(2, value):
        if value%i==0:
            flag=True
            break
if flag:
    print(f"{value} is not prime number")
else:
    print(f"{value} is prime number")