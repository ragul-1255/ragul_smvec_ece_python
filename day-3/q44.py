unit=int(input("enter: "))
bill=(((("",((2*100)+(3*100)+5*(unit-200)))[unit>=200],((2*100)+3*(unit-100)))[unit>100 and unit<=200],2*unit)[unit<=100])
bill=int(bill)
print(bill)