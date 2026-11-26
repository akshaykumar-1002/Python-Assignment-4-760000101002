# Write a Python program to calculate the factorial of a number using the math module.

import math
n=int(input("Enter non-negative integer: "))
print("Factorial:",math.factorial(n) if n>=0 else "Not defined")
