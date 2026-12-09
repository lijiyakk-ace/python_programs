n=int(input("Enter list size: "))
a=[]
for i in range(n):
 num=int(input("Enter a number: "))
 a.append(num)

for i in range(n):
 if a[i]>100:
  a[i]='over'

print("Updated list: ", a)
