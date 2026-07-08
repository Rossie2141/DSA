a=[1,2,3,4,5,6,7]
k=2

def reverse(start,end):
    while start<=end:
        temp=a[start]
        a[start]=a[end]
        a[end]=temp
        start+=1
        end-=1
    print(a)

reverse(0,len(a)-1)
reverse(0,k-1)
reverse(k,len(a)-1)