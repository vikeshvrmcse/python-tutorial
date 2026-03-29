# print("Hello World")
# print("Hello Friend")
# print("Hello Everybody")
# print("Hi, Friend")
# print("Hey, Akash")
# print("Hey, Akash? Who is that?")
# print("Hey Siwangi, What is his name?")
# print("Who is he")
#
# str1 = "1. A variable is name used to refer to a memory location."
# str2 = "2. Variable is known as form of the identifier."
# str3 = "3. In Python, We not need specify type of variable. Because python variable can automatically self find type " \
#        "of variable. "
# str4 = "4. Python variable is case sensitive language."
# str5 = "5. When create variables then store value by interpreter reserve memory location."
# str6 = "6. When a variable is created, a memory location is reserved by the interpreter to store the value."
# str7 = "7. Values of any data type can be stored in variables"
# str8 = "8. Declaration is required in Python. Declaration is done automatically when the variable is assigned a value."
#
# a=5 #number
# b="Hello" #string
#
# c=[2,5,9] #list
#
# print(a,b,c)
#
# #output: 5 Hello [2,5,9]
#
#
# a=5
# print(a)
# a="Hello"
# print(a)
# a=[4,5,6]
# print(a)
#
# a=b=c=d="Pineapple"
# print(a,b,c,d)
#
# e=("a",5,78,34)
# print(e[:3])
#
# d={'name':"akash",'id':100,'dept':"it"}
# print(d)
# d.keys()
# print(d.keys())
# print(d.values())
# a=lambda m,n:m*n
# b=lambda m,n:m+n
# c=lambda m,n:m**n
# s=((a(3,5)),(b(5,6)),(c(4,7)))
# a,*b=s
# print(a,b)
#
# def hello(a,b):
#     return a*b
# a=hello
# print(a(3,6)+hello(4,5))
v=set()

st="aabbcc,,ddll"
l=list(st)
j=""
s=[]
for i in st:
    v.add(i)
print(v)
d=list(v)
for p in d:
    n=0
    for k in st:
        if k==p:
            n+=1
    if n>0:
        print(p,":",n)

sr="Grapes"
print('e' in sr)
# print('e' is sr)
# print('k' not in sr)
# print('p' is not sr)
l='home %s'%('house')
ks="id %d"%(10)
print(l)
print(ks)
j='a'
print(ord(j))
print(hex(94))
print(oct(34))