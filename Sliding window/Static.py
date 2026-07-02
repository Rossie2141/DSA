nums = [2,5,1,2,4,3]

k=3

window_sum=sum(nums[:k])
max_sum=window_sum

for i in range(1,len(nums)-k+1):
    window_sum+=nums[i+k-1]
    window_sum-=nums[i-1]
    max_sum=max(max_sum,window_sum)

print(max_sum)
    
