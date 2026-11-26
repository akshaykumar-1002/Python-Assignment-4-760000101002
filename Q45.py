# Write a Python program to demonstrate the use of the from module import * statement.

from math import *
n=float(input("Non-negative number: "))
if n>=0: print("Square root:",sqrt(n),"Ceiling:",ceil(n))
else: print("Square root is not real")
