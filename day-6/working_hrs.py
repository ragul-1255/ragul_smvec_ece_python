n=int(input("total no. of employees: "))
d=int(input("total no. of working day: "))

for i in range(1,n+1):
    s=0
    for j in range(1,d+1):
        print(f"day{j}")
        hrs=int(input(f"employee {i}:"))
        s+=hrs
    print(f"employee {i} total working hrs: {s}")

