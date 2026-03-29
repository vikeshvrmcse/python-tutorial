from pyfiglet import figlet_format
from keyword import kwlist
def simple():
    print(figlet_format("Hello Universe!"))
def defaultArguments1(first=1,mid=4, last=3):
    print(figlet_format(str(first)+" "+str(mid)+" "+str(last)))
    return


def defaultArguments2(first=None, last=None):
    print(f"First: {first}, Last: {last}")
    return
def keywordArguments(life,secure="Right"):
    print(figlet_format(life if str(type(life))=="<class 'str'>" and isinstance(secure,str) else "I Love You"))
    return

def starArgument(*a):
    print(sorted(a,key=lambda x:x**2))
    return

def doubleStarKeyword(**a):
    print(a)
    print(a.keys())
    print(a.values())
    print(a.items())
    return

