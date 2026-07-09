nums=[1,2,3,4,5,6]

def binary_search(nums,ele, n):
    low=0
    high=n-1
    while low<=high:
        mid=low+(high-low)//2
        if ele==nums[mid]:
            print("Found at position", mid)
            return
        elif ele>nums[mid]:
            low=mid+1
        else:
            high=mid-1

binary_search(nums,6,len(nums))