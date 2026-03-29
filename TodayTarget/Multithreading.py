import time
import threading

def listValue():
    for i in [1,2,3,4]+list(range(5,11)):
        print(f"List value [{i}]")
        time.sleep(1)
vs={1:"value1",2:"value2",3:"value3"}
def dictValue():
    for k, v in vs.items():
        print(f"Key {k}, Value {v}")
        time.sleep(1)

thread1=threading.Thread(target=listValue)
thread2=threading.Thread(target=dictValue)   

thread1.start()
thread2.start()


thread1.join()
thread2.join()

print("done!!!")     