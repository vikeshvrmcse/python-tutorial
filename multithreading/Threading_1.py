import threading
import multiprocessing
import time
import asyncio
def primeChecker(number):
    i=2
    while i<=number//2:
        if number%2==0:
            return False
        i+=1
    return i==(number//2)+1

async def primeNumberGenerator(number=20):
    for i in range(number+1):
        if primeChecker(i):
            print(f"Prime number: {i}")
            await asyncio.sleep(2)


# primeNumberGenerator(10)

print("=====================")
async def fibbonacciNumberGenerator(number=10):
    a,b=0,1
    i=0
    while i<=number:
        print(f"Fibbonacci number: {a}")
        c=a+b
        a=b
        b=c
        await asyncio.sleep(2)
        i+=1
# fibbonacciNumberGenerator(7)

# t1=threading.Thread(target=primeNumberGenerator, args=[10])
# t2=threading.Thread(target=fibbonacciNumberGenerator,args=[10])

# t1.start()
# t2.start()

# t1.join()
# t2.join()


# if __name__=='__main__':

#     p1=multiprocessing.Process(target=primeNumberGenerator,args=[10])
#     p2=multiprocessing.Process(target=fibbonacciNumberGenerator,args=[7])

#     p1.start()
#     p2.start()

#     p1.join()
#     p2.join()


async def main():
    await asyncio.gather(primeNumberGenerator(15), fibbonacciNumberGenerator(10))

asyncio.run(main())