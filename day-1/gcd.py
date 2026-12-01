a=abs(int(input("enter a")))
b=abs(int(input("enter b")))
'''s=0
gcd=0
if(a<b):
    s=a
else:
    s=b
for i in range(1,s):
    if(a%i==0) and (b%i==0):
        gcd=i 

print("GCD:",gcd)
lcm=(a*b)//gcd
print("LCM",lcm)'''
while(y!=0):
    x,y=y,x%y
gcd=x
if(x==0) and (y==0):
    lcm=0
else:
    lcm=abs(x*y)//gcd
