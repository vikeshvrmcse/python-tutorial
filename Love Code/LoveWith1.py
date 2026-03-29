def patternWith1(n):
    for i in range(1,n):
        for j in range(1,n-2):
            if j==4 - i or j==3 or i==n-1:
                print("*",end="")
            else:
                print(" ",end='')
        print()
def patternWith4(n):
    for i in range(1,n):
        for j in range(1,n):
            if j == 5 or i == 5 or j==6-i:
                print("*",end="")
            else:
                print(" ",end="")
        print()

def patternWith5(n):
    for i in range(1,n):
        for j in range(1,6):
            if i==1 or i==4 or i==7 or j==5:
                print("*",end="")
            else:
                print(" ",end="")
        print()
def patternWithI(n):
    for i in range(1,n):
        for j in range(1,n):
            if i==1 or i==4 or i==7:
                print("*",end="")
            else:
                print(" ",end="")
        print()
def loveYou(n):
    li=[''.join([(' Love u ' [(x-y)%8] if ((x*0.05)**2 + (y*0.1)**2-1)**3-(x*0.05)**2*(y*0.1)**3<=0 else ' ') for x in range(-30,30)]) for y in range(15,-15,-1)]
    print("\n".join(li))
loveYou(5)