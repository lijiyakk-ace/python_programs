upperlimit=int(input("Enter the limit: "))
sum=0
for i in range(1, upperlimit):
 if i%6==0 and i%4!=0:
  sum=sum+i

print("Sum : ", sum)
