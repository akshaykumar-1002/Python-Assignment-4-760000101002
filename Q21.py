# Write a Python program to create a function to calculate the sum of digits of a number.

def digit_sum(n): return sum(int(d) for d in str(abs(n)))
print("Sum of digits:",digit_sum(int(input("Integer: "))))
