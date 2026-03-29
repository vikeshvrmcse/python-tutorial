class BinarySearch:
    def __init__(self,arr,target):
        self.arr=arr
        self.length=len(arr)
        self.index=-1
        self.value=None
        self.low=0
        self.high=len(arr)-1
        self.target=target
    def iterativeBinarySearch(self):
        while self.low<=self.high:
            mid=(self.low+self.high)//2
            if self.target==self.arr[mid]:
                self.index=mid
                return self.index
            elif self.target<self.arr[mid]:
                self.high=mid-1
            else:
                self.low=mid+1
        return self.index
    def recursiveBinarySearch(self,low=None, high=None):
        if low is None and high is None:
            low=0
            high=len(self.arr)-1
        if self.low>self.high:
            return -1
        mid=(low+high)//2
        if self.target==self.arr[mid]:
            self.index=mid
            return self.index
        elif self.target<self.arr[mid]:
            self.high=self.recursiveBinarySearch(self.low, mid-1)
        else:
            self.low=self.recursiveBinarySearch(mid+1,self.high)
        return self.index
            
bs1=BinarySearch([12,14,15,16,18],18)
bs1.iterativeBinarySearch()
bs2=BinarySearch([12,14,15,16,18],16)
bs2.recursiveBinarySearch()