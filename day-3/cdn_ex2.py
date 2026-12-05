exp=int(input("enter experience: "))
salary=50000
if(exp>=10):
    f_salary=salary-(salary*0.2)
elif(exp>=6 and exp<10):
    f_salary=salary-(salary*0.15)
elif(exp>=3 and exp<5):
    f_salary=salary-(salary*0.10)
elif(exp<3):
    f_salary=salary-(salary*0.05)

print(f_salary)