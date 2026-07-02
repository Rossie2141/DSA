nums = [2,5,1,2,4,3]

target=5

window_sum=0
left=0

ans=float("inf")


for right in range(len(nums)):
    
    window_sum+=nums[right]
    
    
    while window_sum>=target:
        ans=min(ans,right-left+1)
        window_sum-=nums[left]
        left+=1

print(ans)