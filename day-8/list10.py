lst=list(map(int,input().split(" ")))
tar=int(input("enter target: "))
c=[]
for i in lst:
    if tar==i:
        continue
    else:
        c.append(i)
print(c)
