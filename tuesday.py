nums=input()
t=int(input())
c=0
for i in nums:
    if i.isdigit()and input(i)==t:
        c+=1
print(c)