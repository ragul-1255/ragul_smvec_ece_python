n=input("enter: ")
tar=int(input("enter target: "))
c=0
for i in n:
    if(tar==int(i)):
        c+=1
print(c)