n = int(input("Enter the number of terms: "))

sum = 0

for i in range(1, n + 1):
    fact = 1

    for j in range(1, i + 1):
        fact = fact * j

    term = (i ** 3) / fact
    sum = sum + term

print("Sum of the series =", sum)
