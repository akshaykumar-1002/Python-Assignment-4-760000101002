# Write a Python program to demonstrate importing a specific function from a module.

from math import sqrt
n=float(input("Non-negative number: "))
print("Square root:",sqrt(n) if n>=0 else "Not real")
