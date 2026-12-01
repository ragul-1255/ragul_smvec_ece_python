num=int(input("enter the number: "))
count=0
f=[0]*10
if f[0]==0:
    f[0]=1
while(num!=0):
    digit=int(num%10)
    f[digit]+=1
    num//=10
for i in range(10):
    if(f[i]>0):
        print("frequency of ",i,"is",f[i])
    
