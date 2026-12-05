n=int(input("enter: "))
org=n
s=0
while(n!=0):
    r=n%10
    s+=r
    n//=10
if(org%s==0):
    print("harshaad number")
else:
    print("not harshaad number")
