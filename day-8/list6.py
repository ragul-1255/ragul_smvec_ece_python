e=0
o=0
lst=list(map(int,input().split(" ")))
for i in lst:
    if i%2==0:
        e+=1
    else:
        o+=1
print("Even: ",e)
print("Odd: ",o)