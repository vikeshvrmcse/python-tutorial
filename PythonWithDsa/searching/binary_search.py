def binarySearch(firstindex, lastindex, searchitem,arr):
    if firstindex<=lastindex:
        middle=firstindex+lastindex//2
        if(arr[middle]==searchitem):
            print(arr)
            return middle
        elif searchitem>arr[middle]:
            return binarySearch(middle+1,lastindex,searchitem,arr)
        elif searchitem<arr[middle]:
            return binarySearch(firstindex, middle-1,searchitem,arr)
        else:
            return -2
    return -1

print(f"index value: {binarySearch(0,5,560,[12,34,56,7,55,45])+1}")


def usingIterativeBinarySearch(firstindex, lastindex, searchItem, arr):
    arr.sort()
    while(firstindex<=lastindex):
        middle=firstindex+lastindex//2
        if(arr[middle]==searchItem):
            return middle
        elif searchItem>arr[middle]:
            firstindex=middle+1
        elif searchItem<arr[middle]:
            lastindex=middle-1
        else:
            return -2
    return -1
print(f"index value: {usingIterativeBinarySearch(0,5,56,[12,34,56,7,55,45])+1}")

    