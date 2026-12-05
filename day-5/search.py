n=list(map(int,input().split(" ")))
tar=int(input("target: "))
for i in range(len(n)):
    if(tar==n[i]):
        print("search element found! with index n[%d]"%i)
        
