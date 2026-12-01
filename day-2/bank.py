bal=1000
deposit=int(input("deposit amount: "))
bal+=deposit
withdraw=int(input("withdraw amount: "))
bal-=withdraw
bal*=2
accounts=int(input("enter no. of accounts: "))
bal//=3
print("final balance: ",bal)