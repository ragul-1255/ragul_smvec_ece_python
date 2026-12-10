num=list(map(int,input().split(" ")))
u_n=[]
for i in range(len(num)):
    if(num[i] not in u_n):
        u_n.append(num[i])
print(u_n)
l=0
s=0
for i in range(len(u_n)):
    if(u_n[i]>l):
        l,s=u_n[i],l
        
    else:
        if(u_n[i]>s):
            s=u_n[i]
print(s)