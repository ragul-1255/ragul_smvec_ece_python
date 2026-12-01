time=int(input("enter the time in seconds: "))
hours=time//3600
minutes=(time%3600)//60
seconds=(time%3600)%60
print(hours,minutes,seconds,sep=": ")
