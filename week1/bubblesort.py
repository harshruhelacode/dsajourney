arr = [1,3,5,56,6,2,56,6,26,6,23,6,36,62,7,889,344]


def bubblesort(arr):
    for i in range(len(arr)-1):
        swap = False
        for j in range(len(arr)-i-1):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1] = arr[j+1], arr[j]
                swap = True
        if not swap:
            return arr      
    return arr




#sapce complexity will be O(1)
#time complexity will be O(n^2)