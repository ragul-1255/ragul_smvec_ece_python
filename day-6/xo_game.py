row=int(input("enter the no.of rows:"))
col=int(input("enter the no. of cols: "))
count=0
mat=[]
while(count<=(row*col)):
    for i in range(0,row):
        a=[]*0
        for j in range(0,col):
            a.append(" ")
        mat.append(a)
    
    for i in range(row):
        for j in range(col):
            print(mat[i][j],end=" | ")
        print()
    if(mat[0][0]==mat[1][1]==mat[2][2]=='X' or mat[0][0]==mat[0][1]==mat[0][2]=='X' or mat[1][0]==mat[1][1]==mat[1][2]=='X' or mat[2][0]==mat[2][1]==mat[2][2]=="X" or mat[0][2]==mat[1][1]==mat[2][0]=="X"):
            print("user X won")
            break
    elif(mat[0][0]==mat[1][1]==mat[2][2]=='O' or mat[0][0]==mat[0][1]==mat[0][2]=='O' or mat[1][0]==mat[1][1]==mat[1][2]=='O' or mat[2][0]==mat[2][1]==mat[2][2]=="O" or mat[0][2]==mat[1][1]==mat[2][0]=="O"):
            print("user O won")
            break
    if(count<(row*col)):
        u_r=int(input("enter row:"))-1
        u_c=int(input("enter col: "))-1
    
        if mat[u_r][u_c]==" ":
         
            if(count%2==0):
                mat[u_r][u_c]="X"
            else:
                mat[u_r][u_c]="O"
            count+=1
        else:
            print("The positions are already taken by the another user!\n Please enter new position")
    else:
         break
    