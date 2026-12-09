def add(*args):
    """This function adds variable length arguments."""

    sum = 0

    for i in args:
        sum = sum + i

    return sum

print("Sum =", add(10, 20))
print("Sum =", add(10, 20, 30))
print("Sum =", add(10, 20, 30, 40))

print("\nFunction Docstring:")
print(add.__doc__)
