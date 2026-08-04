def next_greater(nums):
    n=len(nums)
    res=[0]*n
    stack=[]

    for i in range(n-1,-1,-1):
        while stack and stack[-1]<=nums[i]:
            stack.pop()

        if not stack:
            res[i]=-1
        else:
            res[i]=stack[-1]

        stack.append(nums[i])
    return res

print(next_greater([4, 12, 5, 3, 1, 2, 5, 3, 1, 2,4, 6]))