n=int(input("Enter a number: "))
odd=0
even=0

while(n>0):
  digit=n%10
  if(n%2==0):
    even=even+1
  else:
    odd=odd+1
  n=n//10

print("Even digits: ", even)
print("Odd digits: ",odd)
