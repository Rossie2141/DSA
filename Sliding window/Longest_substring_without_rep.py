s = "abcabcbd"

left=0
seen=set()
best=0

for right in range(len(s)):
    
    while s[right]  in seen:
        left+=1
        seen.remove(s[right])
    
    seen.add(s[right])
    best=max(best,right-left+1)


print(best)
        