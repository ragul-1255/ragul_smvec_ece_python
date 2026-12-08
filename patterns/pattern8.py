num=int(input())
n=num
'''
for i in range(0,n-1):
    for j in range(i,n):
        print(" ",end=" ")
    for j in range(0,i+1):
        print("*",end=" ")
    for j in range(0,i):
        print("*",end=" ")
    print()
for i in range(0,n):
    for j in range(0,i+1):
        print(" ",end=" ")
    for j in range(i,n):
        print("*",end=" ")
    for j in range(i,n-1):
        print("*",end=" ")
    print()


'''

for i in range(0,num):
    if i<=(n//2):
        space=(n//2)-i
        stars=i*2+1
    else:
        space=i-(n//2)
        stars=stars-2
    for j in range(0,space):
        print(" ",end=" ")
    for j in range(0,stars):
        print("*",end=" ")
    print()