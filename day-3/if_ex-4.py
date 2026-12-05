passw=input("enter the password: ")
c=1
for i in passw:
    c+=1
if(c<=8):
    print("password must be within 8 characters ")
else:
    print("password accepted")

        