amt=int(input("enter the amount: "))
ist=0
if(amt>=500000):
    ist=amt*0.08
elif(amt<500000 and amt<=200000):
    ist=amt*0.06
elif(amt<50000 and amt<200000):
    