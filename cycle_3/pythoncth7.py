a=[]
b=[]

n1=int(input("Enter size of first list: "))
for i in range(n1):
  num1=int(input("Enter number: "))
  a.append(num1)

n2=int(input("Enter the size of second list: "))
for i in range(n2):
  num2=int(input("Enter number: "))
  b.append(num2)

if len(a)==len(b):
  print("Both lists have same length")
else:
  print("Both lists have different length")

if sum(a)==sum(b):
  print("Both lists have same sum")
else:
  print("Both lists have different sum")

common=True
for num in a:
  if num in b:
    common=True

if common==True:
  print("Both lists have some common values")
else:
  print("Both lists contain no common values")

