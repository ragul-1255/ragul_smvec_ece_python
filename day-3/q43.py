p=float(input("enter :"))
dis=((("","20")[p>=10000],"10")[p>=5000 and p<10000],"5")[p>=2000 and p<5000]
dis=float(dis)/100
print("discount: ",dis)
print(p-(p*dis))