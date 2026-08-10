def left_rotate_by_one(nums):
    first=nums[0]
    for i in range(1,len(nums)):
        nums[i-1]=nums[i]
    nums[-1]=first
    return nums


nums = [1, 2, 3, 4, 5]  
print(left_rotate_by_one(nums))