def heapify(arr, length, generatedIndex):
    largest=generatedIndex
    left=2*generatedIndex+1
    right=2*generatedIndex+2
    if left<length and arr[left]>arr[largest]:
        largest=left
    if right < length and arr[right]>arr[largest]:
        largest=right
    if largest != generatedIndex:
        arr[generatedIndex], arr[largest]=arr[largest],arr[generatedIndex]
        heapify(arr, length, largest)
        print(largest)
def buildHeap(arr, length):
    startIndex=(length//2)-1
    for i in range(startIndex, -1, -1):
        heapify(arr, length, i) 
def printHeap(arr, length):
    print(f"Implemented Heap data structure")
    for i in range(length):
          print(arr[i],end=" ")
arr=[1,3,5,4,6,13,10,9,8,15,17]
length=len(arr)
buildHeap(arr, length)
printHeap(arr, length)