data=list(map(int,input().split(" ")))
s=[]
f=[0]*10
for i in data:
    f[i]+=1
    if i not in s:
        s.append(i)

for i in s:
    print(i,f[i])


