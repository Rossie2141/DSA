def move_all_zeros(arr):
    zeros=0
    
    for i in range(len(arr)):
        
        if arr[i]!=0:
            
            arr[i],arr[zeros]=arr[zeros],arr[i]
            zeros+=1
    
    return arr




a=[1, 2, 0, 4, 3, 0, 5, 0]

print(move_all_zeros(a))
