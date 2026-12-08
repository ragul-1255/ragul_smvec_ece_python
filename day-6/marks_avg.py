n=int(input())
m=int(input())
for i in range(n):
    total=0
    print(f"Student{i+1}")
    for j in range(m):
        marks=int(input("enter marks: "))
        total+=marks
    print(f"Student{i+1} total marks:",total)
    print(f"Student{i+1} average: ",total//m)
