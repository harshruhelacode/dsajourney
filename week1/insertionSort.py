arr = [1,3,5,56,6,2,56,6,26,6,23,6,36,62,7,889,344]



def insertSort(arr):
    for i in range(1,len(arr)):
        currNum = arr[i]
        j = i-1

        while j>=0 and arr[j]>currNum: 
            arr[j+1] = arr[j]
            j-=1
        arr[j+1] = currNum    
    return arr 


print(insertSort(arr))

#worst case complexity O(n^2)
# space complexity is O(n)