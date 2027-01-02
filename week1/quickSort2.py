nums = [1,3,5,2,56,365,256,2,36,667,231,78,37]

def quickSort(low,high,nums):
    if low<high:
        fixedPosition = fixIndex(low,high,nums)
        quickSort(low,fixedPosition-1,nums)
        quickSort(fixedPosition+1,high,nums)
    return nums     

def fixIndex(low,high,nums):
    i = low
    j = high
    pivot = nums[low]
    while i<j:
        while i<high and pivot>=nums[i]:
            i+=1
        while j>low and pivot<=nums[j]:
            j-=1 
        if i<j:
            nums[i],nums[j] = nums[j], nums[i]        
    nums[low],nums[j] = nums[j],nums[low]    
    return j     

print(quickSort(0,len(nums)-1,nums))