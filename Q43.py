# Write a Python program to import the math module and calculate the square root and factorial of a number.

import math
n=float(input("Non-negative number: "))
if n>=0: print("Square root:",math.sqrt(n))
else: print("Square root is not real")
k=int(input("Non-negative integer for factorial: "))
print("Factorial:",math.factorial(k) if k>=0 else "Not defined")
