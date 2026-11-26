# Write a Python program to demonstrate the use of ceil(), floor() and sqrt() functions.

import math
n=float(input("Enter a number: "))
print("Ceil:",math.ceil(n),"Floor:",math.floor(n))
print("Square root:",math.sqrt(n) if n>=0 else "Not real")
