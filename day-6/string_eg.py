'''
n="kumar"
d="ECE"
gpa=9.4
print("my name is %s and i am studying in %s with gpa of %.2f"%(n,d,gpa))
print("my name is {} and my age is {}".format(n,d))
print("Hello \"mr.kubendra\" \n what are you doing here ? ",chr(128512))
'''

word=input().lower()
v=0
c=0

for i in word:
    if i.isalpha():
        if i in "aeiou":
            v+=1
        else:
            c+=1
    else:
        print("{} is not a chracter ".format(i))
print(v,c)