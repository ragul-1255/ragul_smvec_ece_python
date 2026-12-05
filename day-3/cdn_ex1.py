amt=int(input("enter the amount:"))
balance=10000
if(amt>0):
    if(amt%100==0):
        if(balance>=amt):
            balance-=amt
            if(balance<1000 ):
                print("minimum balance should be maintained so can't withdraw !!")
                balance+=amt
        else:
            ("insufficient balance !!")
    else:
        print("atm only have 100 rupees notes ")
else:
    print("amount can't be negative")
print("balance: ",balance)