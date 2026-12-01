'''d=int(input("enter decimal value:"))
while(d!=0):
    b=d%2
    print(b,end="")
    d//=2
'''
for i in range(15):
    for j in range(3,0,-1):
        print((j>>i)&1)

