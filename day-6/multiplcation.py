n=int(input())
m=int(input())
for i in range(1,n+1):
    print("Table: ",i)
    for j in range(1,m+1):
        print(i,"x",j,"=",i*j)
    print()