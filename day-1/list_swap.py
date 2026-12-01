lst=list(input())
n=len(lst)
for i in range(0,n-1,2):
    temp=lst[i]
    lst[i]=lst[i+1]
    lst[i+1]=temp

print(lst)