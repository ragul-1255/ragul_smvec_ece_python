num=list(map(int,input().split(" ")))
c=[]
for i in range(1,11):
    if i not in num:
        c.append(i)
print(c)