num=list(map(int,input().split(" ")))
p=[]
n=[]
z=[]
for i in num:
    if i>0:
        p.append(i)
    elif i<0:
        n.append(i)
    else:
        z.append(i)

print(p)
print(n)
print(z)