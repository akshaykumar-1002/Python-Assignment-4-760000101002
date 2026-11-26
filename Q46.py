# Write a Python program to demonstrate importing a module using an alias.

import math as m
n=float(input("Non-negative number: "))
print("Square root:",m.sqrt(n) if n>=0 else "Not real")
print("Pi:",m.pi)
