n=list(map(int,input().split(" ")))
num=[]
for i in range(len(n)):
    if(n[i] not in num):
        num.append(n[i])
print(num)