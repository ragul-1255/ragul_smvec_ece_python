n=int(input("enter no of students: "))
m=int(input("enter no of days: "))
a_t=[]
for i in range(m):
    a_d=[]*0
    for j in range(n):
        a_d.append(input("enter attendence:"))
    a_t.append(a_d)
for i in range(m):
    print(f"day {i+1}:")
    for j in range(n):
        print(a_t[i][j],end=' ')
    print()
