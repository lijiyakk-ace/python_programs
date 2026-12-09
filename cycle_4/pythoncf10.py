def fact(n):
    f = 1

    for i in range(1, n + 1):
        f = f * i

    return f


def p(n, r):
    return fact(n) // fact(n-r)


def c(n, r):
    return fact(n) // (fact(r) * fact(n-r))


n = int(input("Enter n: "))
r = int(input("Enter r: "))

if n >= 0 and r >= 0 and r <= n:
    print("Permutation =", p(n, r))
    print("Combination =", c(n, r))
else:
    print("Invalid input")
