pin_c="2004"
pin=input("enter 4 pin:")
c=0
for i in pin:
    c+=1
if(c>4):
    print("INVALID PIN Format")
elif(pin==pin_c):
    print("Access Granted")
else:
    print("Incorrect PIN")