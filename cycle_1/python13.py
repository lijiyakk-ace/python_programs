num=int(input("Enter a number: "))
rev=0
n=num
while(num>0):
  d=num%10
  rev=rev*10+d
  num=num//10

print("Reversed : ", rev)
