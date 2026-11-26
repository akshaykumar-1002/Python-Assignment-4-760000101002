# Write a Python program to find the maximum and minimum values from a given collection using built-in functions.

a=[float(x) for x in input("Enter values: ").split()]
if a: print("Maximum:",max(a),"Minimum:",min(a))
else: print("No values entered.")
