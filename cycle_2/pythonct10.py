n=int(input("Enter a number: "))
temp=n
total=0
while temp>0:
 digit=temp%10
 total=total+digit
 temp=temp//10

if total>0:
 for i in range(2, total):
  if(total%i==0):
   print(f"{total} is not a prime number.")
   break
  else:
   print(f"{total} is a prime number.")
   break
else:
 print(f"{total} is not a prime number.")
