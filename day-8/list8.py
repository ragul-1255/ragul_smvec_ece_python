lst1=list(map(int,input().split(" ")))
lst2=list(map(int,input().split(" ")))
c=[]
i=0
l=len(lst1)
while(i<l):
    if lst1[i] and lst2[i] not in c:
        c.append(lst1[i])
        c.append(lst2[i])
    i+=1
        
    
print(c)