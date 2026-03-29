class ArrayRotaion:
    def __init__(self):
        print("Rotate array")
    def firstWay(self,arr,start,end):
        no_reverse=end-start+1
        count=0
        while((no_reverse)//2!=count):
            arr[start+count],arr[end-count]=arr[end-count],arr[start+count]
            count+=1
        return arr
    def leftRotateArray(self,arr,d):
        start=0
        end=len(arr)-1
        self.firstWay(arr,start,end)
        
        start=0
        end=len(arr)-d-1
        self.firstWay(arr,start,end)

        start=len(arr)-d
        end=len(arr)-1
        self.firstWay(arr,start,end)
        return arr
    def withListClicing(self,arr,d):
        temp=[]
        i=0
        n=len(arr)
        while i<d:
            temp.append(arr[i])
            i=i+1
        i=0
        while d<n:
            arr[i]=arr[d]
            i=i+1
            d=d+1
        arr[:]=arr[:i]+temp
        return arr
a=ArrayRotaion()
av=[1,2,3,4,5,6,7,8]
av1=[1,2,3,4,5,6,7,8]

vl=a.leftRotateArray(av,2)
print(vl)

print(a.withListClicing(av1,2))