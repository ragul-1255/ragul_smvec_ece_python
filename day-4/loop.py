n=123
org=n
while(n!=0):
    d=n%10
    rev=rev*10+d
    n//=10
print(org,rev)
