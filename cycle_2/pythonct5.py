s=input("Enter a string: ")
for i in range(len(s)):
 if s.find(s[i])==i:
  print(s[i], ":",s.count(s[i]))
