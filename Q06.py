# Write a Python program to calculate the square root of a number using the math module.

import math
n=float(input("Enter non-negative number: "))
print("Square root:",math.sqrt(n) if n>=0 else "Not real")
