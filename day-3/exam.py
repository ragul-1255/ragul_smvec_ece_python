fees=input("fees paid(yes/no):")
if(fees.lower()=="yes"):
    hall_ticket=input("hallticket(yes/no):")
    if(hall_ticket.lower()=="yes"):
        id=input("id(yes/no):")
        if(id.lower()=="yes"):
            print("you can write exam")
        else:
            print("bring your id card")
    else:
        print("bring your hallticket")
else:
    print("pay your fees")