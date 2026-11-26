# Write a Python program to calculate the GCD and LCM of two numbers using mathematical functions.

import math
a=int(input("First integer: ")); b=int(input("Second integer: "))
g=math.gcd(a,b); l=abs(a*b)//g if g else 0
print("GCD:",g,"LCM:",l)
