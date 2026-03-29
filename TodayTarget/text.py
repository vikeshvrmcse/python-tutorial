n1:float=1.25
n2:int=-10
n3:complex=3+4j

print(abs(n1))
print(abs(n2))
print(abs(n3))

voters:list[int]=[1,1,1,0,1]
voters1:list[int]=[0,0,0,0,0]
voters2:list[int]=[1,1,1,1,1]

print(all(voters))
print(all(voters1))
print(all(voters2))

print(any(voters))
print(any(voters1))
print(any(voters2))


text:str='Bjorn ar en bjorn'
print(ascii(text))

my_chars:list[str]=['α','%','β']

print(ascii(my_chars))

print(bin(1000))
print(bin(-5))
print(bin(0))
print(bin(-5))

print(bin(1_000_001))

print(bool('Bob'))
print(bool('0'))
print(bool(''))
print(bool(0+0j))
print(bool(0))
print(bool([]))
print(bool(()))
print(bool({}))
print(bool(set()))
print(bool(0.0))
print(bool(float()))
print(bool(bool()))

print(bool(print()))

my_obj:str='Bob'
print('================')

def greet(name:str)->None:
    print(f'Your name: {name}')

print(callable(greet))
print(callable(greet('Hi')))

# for i in range(65,128):
#     print(chr(i),end=' ')

# print()
# st='''ABCDEFGHIJKLMNOPQRSTUVWXYZ[\]^_`abcdefghijklmnopqrstuvwxyz{|}~⌂'''
# for i in st:
#     print(ord(i),end=' ')

print(complex())
print(complex(5))
print(complex(3.56))
print(complex(3.1e6+10j))
print(complex(3e2+1e2j))
print(complex(3e2,1e2j))
print(complex(3e2,1e2))
print(complex("3e2+1e2j"))

empty:dict=dict()
print(empty)

container:list[str, int]=[('a',1),('b',2)]
print(dict(container))

print(dict(['aF','bD']))

print(divmod(1.78,5.65))

print(enumerate('vikesh-kumar-verma-brach-csit-fourth-year-mjpru'.split()))
details=list(enumerate('vikesh-kumar-verma-brach-csit-fourth-year-mjpru'.split('-')))
print(details)
details=list(enumerate('vikesh-kumar-verma-brach-csit-fourth-year-mjpru'.split('-'),start=1))
print(details)
print(dict(enumerate('vikesh-kumar-verma-brach-csit-fourth-year-mjpru'.split('-'),start=1)))


names:list[str]=['vinay','vikash','vikesh','salesh','ritesh','vandana','vaibhav','niharika']

fav_name:filter=filter(lambda x:x[0].lower()=='v',names)
print(tuple(fav_name))

# obj_dict:dict={"float":float(),"int":int(),"bool":bool(),"str":str(),"complex":complex(),"set":set(),"dir":dir(),"global":globals()}
# for key,value in obj_dict.items():
#     print(value)


def create_name(name:str)->str:
    """This function is identify 2nd position of value is equal to 'a'

    Args:
        name (str): provide only name in string not any type allow except string

    Returns:
        str: String is sequence of characters used for meaning full information and not changeble object inside value.
    """
    value=True
    print(locals())
    return name[name.index('a')]==1
create_name('vakash')
# print(help(create_name))    


l1:list[int]=[1,2,4]
l2:list[int]=[1,2,4]

l3:list[int]=l2

print(l1==l2)
print(l1 is l2)
print(l2 is l3)

print(f'{id(l1)=}')
print(f'{id(l2)=}')
print(f'{id(l3)=}')






