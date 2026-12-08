r=int(input("no. of rows: "))
c=int(input("no. of cols: "))

final_book=[]

s=0
while(s!=(r*c)):
    seat=input("do you want to book seat(yes/no)").lower()
    if(seat=="yes"):
        s_row=int(input("enter row: "))
        s_col=int(input("enter col: "))
    else:
        print("thank you!")
        break
    for i in range(r):
        book=[]*0
        for j in range(c):
            book.append("nb")
        final_book.append(book)
    if(final_book[s_row-1][s_col-1]=="nb"):
        final_book[s_row-1][s_col-1]="bo"
        s+=1
    else:
        print("already booked")
    for i in range(r):
        for j in range(c):
            print(final_book[i][j],end=" ")
        print()
    