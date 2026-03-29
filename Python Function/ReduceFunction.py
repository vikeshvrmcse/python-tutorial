
lis1=[1,2,3,4,5,6,7,8]
from functools import reduce
g=reduce(lambda x,y:x+y,lis1)
print(g)