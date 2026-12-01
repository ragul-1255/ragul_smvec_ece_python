a=int(input("enter number"))
l=0
s=9
if a==0:
    l=0
    s=0
while(a!=0):
    mod=int(a%10)
    if(mod>=l):
        l=mod
    if(mod<=s):
        s=mod
    a=int(a/10)
print("largest",l,"smallest",s)
