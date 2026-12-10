num=list(map(int,input().split(" ")))
non_z=[]
zero=[]
for i in num:
    if i==0:
        zero.append(i)
    else:
        non_z.append(i)
non_z.extend(zero)
print(non_z)