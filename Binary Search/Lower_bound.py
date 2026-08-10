def lowe_bound_finder(nums,target):
    n=len(nums)
    low,high=0,n-1
    ans=n
    
    while low<=high:
        mid=(low+high)//2
        if nums[mid]>=target:
            ans=mid
            high=mid-1
        else:
            low=mid+1
    return ans

nums = [1, 2, 2, 3]
x = 2
print(lowe_bound_finder(nums,x))
            