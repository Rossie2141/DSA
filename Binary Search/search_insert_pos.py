a=[3,6,9,15,16,19,21]

def binary_search(nums,ele,n):
    low=0
    high=len(nums)-1
    while low<=high:
        mid = low+(high-low) // 2
        if ele==nums[mid]:
            print("Element found at pos:", mid)
            return
        elif ele<nums[mid]:
            high=mid-1
        else:
            low=mid+1
    print("Element not found, but we can insert it in postion", low)


binary_search(a,4,len(a))