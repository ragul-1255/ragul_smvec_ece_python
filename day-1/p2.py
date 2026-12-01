a=int(input("enter number"))
org=a
n=len(str(a))
while (a!=0):
    mod=int(a%10)
    sum+=mod**n    
    a=int(a/10)
if(sum==org):
    print("armstrong")
else:
    print("not armstrong")
