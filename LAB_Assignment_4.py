import statistics

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

print("\nArithmetic Operations:")
print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)

if b != 0:
    print("Division:", a / b)
else:
    print("Division not possible")

numbers = [10, 20, 30, 40, 50]

print("\nStatistical Calculations:")
print("Numbers:", numbers)
print("Mean:", statistics.mean(numbers))
print("Median:", statistics.median(numbers))
print("Standard Deviation:", statistics.stdev(numbers))

