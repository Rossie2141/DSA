a=[1,3,4,7,9,11,13,19]
target=15

def two_sum(nums,target):
    i,j=0,len(nums)-1

    while i<=j:
        if a[i]+a[j]==target:
            return a[i],a[j]
        elif a[i]+a[j]<target:
            i+=1
        else:
            j-=1
    return False


print(*two_sum(a,target))
