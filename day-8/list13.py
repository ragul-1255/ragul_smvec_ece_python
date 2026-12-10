num=list(map(int,input().split(" ")))

lead=[]
for i in range(len(num)):
    l=0
    for j in range(i,len(num)):
        if num[i]>=num[j]:
            l+=1
    if l==len(num)-(i):
        lead.append(num[i])
print(lead)