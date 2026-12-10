a=[1,2,"hello",3]
# append

new_val=5
n=[0]*(len(a)+1)
for i in range(len(n)):
    if i==len(n)-1:
        n[i]=new_val
    else:
        n[i]=a[i]
print("append",n)

#insert
tar_index=4
val=20
n=[0]*(len(a)+1)
for i in range(len(n)):
    if(i<tar_index):
        n[i]=a[i]
    elif(i>tar_index):
        n[i]=a[i-1]
    else:
        n[i]=val
print("insert",n)


#extend
a=[1,2,3]
ex=[4,5,6]
n=[0]*(len(a)+len(ex))
print(n)
for i in range(len(n)):
    if i<len(a):
        n[i]=a[i]
    else:
        n[i]=ex[i-len(ex)-1]

print("extend",n)

#remove()
a=[1,2,3]
rem=2
if rem in a:
    n=[0]*(len(a)-1)
    for i in range(len(a)):
        '''if i:
            n[i]=a[i]
    print("remove:",n)       
else:
    print(-1)
'''





