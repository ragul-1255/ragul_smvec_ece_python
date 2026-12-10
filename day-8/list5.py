lst1=[1,2,3,4]
lst2=[3,2,3,2]
c=[]
for i in lst1:
    if i in lst2 and i not in c:
        c.append(i)
print(c)