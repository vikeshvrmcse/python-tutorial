def search(nums,target):
    first, last=0, len(nums)-1
    li=[]
    
    while first<=last:
        
        mid=(first+last)//2
        if len(nums)==0:
            return [-1,-1]
        if nums[mid]==target:
            li.append(mid)
            first=mid+1
        elif nums[mid]<target:
            first=mid+1
        else:
            last=mid-1 
    return li
    
data=search([8,8,8,8],8)
print(data)