n=int(input())
'''
for i in range(0,n-1):
    for j in range(i,n):
        print(" ",end=" ")
    for j in range(0,i+1):
        print("*",end=" ")
    print()
for i in range(0,n):
    for j in range(0,i+1):
        print(" ",end=" ")
    for j in range(i,n):
        print("*",end=" ")
    print()

'''

for i in range(0,n):
    if i<=(n//2):
        stars=i+1
        space=(n//2)-i
    else:
        stars=stars-1
        space=space+1
    for j in range(0,space):
        print(" ",end=" ")
    for j in range(0,stars):
        print("*",end=" ")
    print()