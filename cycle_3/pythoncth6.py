n=int(input("Enter size of list: "))
a=[]
for i in range(n):
  num=int(input("Enter number: "))
  a.append(num)

b=[]
for num in a:
  if num%2!=0:
    b.append(num)

print("Updated list: ",b)
