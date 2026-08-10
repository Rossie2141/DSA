def find_leader(nums):
    n=len(nums)
    max_ele=nums[-1]
    ans=[max_ele]
    
    for i in range(n-2, -1,-1):
        if nums[i]>max_ele:
            ans=[nums[i]]+ans
            max_ele=nums[i]
    return ans


nums=[10, 22, 12, 3, 0, 6] 
print(find_leader(nums))