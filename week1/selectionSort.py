arr = [1,3,5,56,6,2,56,6,26,6,23,6,36,62,7,889,344]

def selectionSort(arr):
    for i in range(len(arr)-1):
        minIndex = i
        for j in range(i+1,len(arr)):
            if arr[j]<arr[minIndex]:
                minIndex = j 
        arr[minIndex],arr[i] = arr[i], arr[minIndex]        

    return arr


#time complexity will be O(n**2)
#space complexity will be o(1)
print(selectionSort(arr))