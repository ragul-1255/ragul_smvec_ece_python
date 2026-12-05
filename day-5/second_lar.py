n=int(input("enter: "))
lar=int(input("enter: "))
second=None
for i in range(n-1):
    num=int(input("enter:"))
    if(num>lar ):
            second=lar
            lar=num
    elif(num<lar):
        if(num>second or second is None):
            second=num
if second is None:
     print("No second largest distinct number ")
else:
    print(second)