n=int(input())
for i in range(0,n):
    if i<=(n//2):
        stars=i+1
    else:
        stars=stars-1
    for j in range(0,stars):
        print("*",end=" ")
    print()