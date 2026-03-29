class FirstTwoEnd:
    def __init__(self):
        pass
    def usingFor(self, arr, d):
        n=len(arr)
        for i in range(d):
            x=arr[0]
            for j in range(len(arr)-1):
                arr[j]=arr[j+1]
            arr[n-1]=x
        return arr
    def usignSclicing(self, arr,d):
        return arr[d:]+arr[:d]
    def usingExpression(self,arr,d):
        return [arr[(i+d)%len(arr)] for i in range(len(arr))]

f=FirstTwoEnd()
v1=[1,2,3,4,5,6,7]
v2=[1,2,3,4,5,6,7]
print(f.usingFor(v1,2))
print(f.usignSclicing(v2,2))