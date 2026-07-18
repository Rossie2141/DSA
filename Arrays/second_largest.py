def second_largest(arr):
    first,second=-1,-1
    
    for i in arr:
        if i>first:
            second=first
            first=i
        elif i>second and i<first:
            second=i
    
    return second

nums=[12, 35, 1, 10, 34, 1]
print(second_largest(nums))