a=list(map(int, input("Enter numbers: ").split()))
b=[n for n in a if n>0]
print("Positive integers: ",b)


c=list(map(int, input("Enter numbers: ").split()))
d=[n*n for n in c]
print("Squares: ",d)


s=input("Enter a word: ")
vowels=[n for n in s if n in 'aeiou']
print("Vowels: ", vowels)


word=input("Enter a word: ")
e=[ord(n) for n in word]
print("Ordinal values: ",e)
