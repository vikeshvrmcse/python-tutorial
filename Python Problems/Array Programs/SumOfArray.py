from functools import reduce
from collections import Counter
class SumOfArray:
    def __init__(self,arr):
        self.arr=arr
        self.sum=0
    def useSum(self):
        return sum(self.arr)
    def useIterate(self):
        for i in self.arr:
            self.sum+=i
        return self.sum
    def divideAndConquer(self,arr, low, high):
        if low==high:
            return arr[low]
        mid=(low+high)//2
        sum_of_left=self.divideAndConquer(arr, low, mid)
        sum_of_right=self.divideAndConquer(arr,mid+1, high)
        return sum_of_left+sum_of_right
        
    def useReduce(self):
        self.sum=reduce(lambda a,b:a+b,self.arr)
        return self.sum
    def useEnumrate(self):
        self.sum=0
        for i,val in enumerate(self.arr):
            self.sum+=val
        return self.sum
    def useCounter(self):
        cntr=Counter(self.arr)
        self.sum=0
        for self.key, self.value in cntr.items():
            self.sum+=self.key*self.value
        return self.sum

val=SumOfArray([1,2,3,4,5])
print(val.divideAndConquer([1,2,3,4,5],0,4))
print(val.useSum())
print(val.useIterate())
print(val.useCounter())
print(val.useEnumrate())
print(val.useReduce())