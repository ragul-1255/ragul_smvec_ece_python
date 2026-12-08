
print("MENU")
print('''
1. Idly   : 10
2. Dosa   : 10
3. Briyani: 100
4. Parotta: 20
5. exit
''')
order=0
total_price=0
c=True
while(c):    
       order=input("enter your order:")
       match (order):
              case "Idly":
                     price=10
              case "Dosa":
                     price=10
              case "Briyani":
                     price=100
              case "Parotta":
                     price=20
              case "exit":
                     break
              case _:
                     print("enter correct item from the menu")
       qty=int(input("enter the qty:"))
       total_price=total_price+(qty*price)
print("bill ",total_price)
       