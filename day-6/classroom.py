r=int(input("row: "))
c=int(input("cols: "))
s=0
for i in range(r):
    for j in range(c):
        s+=1
        if(s<10):
            print(s,end="  ")
        else:
            print(s,end=" ")
    print()