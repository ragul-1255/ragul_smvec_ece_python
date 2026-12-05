username="Ragul"
password=1234
u_correct=username == input()
p_correct=password == int(input())
active=True
print(("login not successful","login successful")[u_correct and p_correct and active])