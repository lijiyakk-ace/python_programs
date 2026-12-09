s=input("Enter a line of text: ")
words=s.split()
d={}
for i in words:
 if i in d:
   d[i]=d[i]+1
 else:
   d[i]=1

print("Word frequesncy: ",d)
