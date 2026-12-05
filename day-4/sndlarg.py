n=int(input("enter length: "))
lar=int(input("enter number: "))
second=0
for i in range(n-1):
    second=int(input("enter number: "))
    if second>lar:
        second,lar=lar,second

print(second) 
