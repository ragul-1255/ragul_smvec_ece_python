marks=[[70,80,90],[85,75,80],[90,95,85]]
row=0
l=0
for r,i in enumerate(marks):
    s=0
    for j in i:
        s+=j
    if s>l:
        l=s
        row=r+1
print(row,l)       
