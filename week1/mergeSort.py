arr = [1,3,5,56,6,2,56,6,26,6,23,6,36,62,7,889,344]


def mergeSort(arr):

    if len(arr) <= 1:
        return arr
    
    mid = len(arr)//2
    left = mergeSort(arr[:mid])
    right = mergeSort(arr[mid:])
    return addSort(left,right)



def addSort(left, right):
    arr = []
    i=0
    j=0
    while i< len(left) and j<len(right):
        if left[i]<right[j]:
            arr.append(left[i])
            i+=1
        else:
            arr.append(right[j])    
            j+=1

    while i<len(left):
        arr.append(left[i])
        i+=1    
    while j<len(right):
        arr.append(right[j])
        j+=1
    return arr 

print(mergeSort(arr))

#worst case complexity will be nlogn 
#space complexity will be O(n)