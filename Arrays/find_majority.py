def find_majority(nums):
    majority=nums[0]
    count=1
    
    for i in range(1, len(nums)):
        if nums[i]==majority:
            count+=1
        elif count==0:
            majority=nums[i]
            count+=1
        else:
            count-=1
    
    if nums.count(majority)>(len(nums)//2):
        return majority
    return False


a = [2, 2, 1, 2, 3, 2, 2]
print(find_majority(a))