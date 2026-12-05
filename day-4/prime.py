
n=int(input("enter: "))
c=0
'''
for i in range(1,n+1):
    if(n%i==0):
        c+=1
if c==2:
    print("prime")
else:
    print("not prime")
'''
is_prime=True
if n<2:
    is_prime=False
else:
    for i in range(2,n):
        if n%i==0:
            is_prime=False
            break
if is_prime:
    print("Prime")
else:
    print("Not prime")

