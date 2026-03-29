# def function(nums):
#     swap_count=0
#     comparision=0
#     for i in range(len(nums)):
#         for j in range(i+1,len(nums)):
#             if nums[i]>nums[j]:
                
#                 nums[i], nums[j]=nums[j], nums[i]
#                 swap_count+=1
#             comparision+=1
            
            

#     print(nums)
#     return swap_count, comparision


# nums=[12,7,5,19,8,3]
# print(function(nums))

# def function(num):
#     for i in range(num):
#         for j in range(i):
#             if j<num:
#                 print(" ", end="")
#             else:
#                 print("*", end="")
        
#         print()
        

#function(5)
# def function(size):
#     for i in range(size, -1, -1):
#         for j in range(i, size+1):
#             print("  ", end="")
#         for j in range(1, i):
#             print("* ",end="")
#         for j in range(1, i+1):
#             print("* ", end="")
#         print()


#     for i in range(1, size+1):
#         for j in range(i, size+1):
#             print("  ", end="")
#         for j in range(1, i):
#             print("* ",end="")
#         for j in range(1, i+1):
#             print("* ", end="")
#         print()
# function(5)
#find all duplicate,
#count
#print duplicate in sorted descendig order

def function(nums):
    st=set()
    lst=[]
    for i in nums:
        if i not in st:
            st.add(i)
        else:
            lst.append(i)
    
    print(f"duplicate {lst}")
    print(f"count {len(lst)}")
    lst.sort()
    # print(f"print descending order: {sorted(dct.keys(),key=lambda x:x[0])}")
    print(f"print descending order: {lst}")



function([7, 15,22,7, 15,9, 22,7,3,5,9,12,22])  