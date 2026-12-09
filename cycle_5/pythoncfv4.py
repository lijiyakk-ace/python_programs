import palindrome

s=input("Enter a string: ")

long=""
n=len(s)

for i in range(n):
  for j in range(i+1, n+1):
    sub=s[i:j]

    if palindrome.ispalindrome(sub) and len(sub)>len(long):
         long=sub

print("Longest substring: ", long)
