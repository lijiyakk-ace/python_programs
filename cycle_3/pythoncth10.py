start=int(input("Enter starting range: "))
end=int(input("Enter ending range: "))
result=[i*i for i in range(32,100) if (start<=i*i<=end) and all(d in '02468' for d in str(i*i))]
print("Result: ", result)
