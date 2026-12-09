names=[]
for i in range(5):
 name=input("Enter first name: ")
 names.append(name)
count=0
for name in names:
 for ch in name:
  if(ch=='a' or ch=='A'):
   count=count+1

print("Total occurances of a: ", count)
