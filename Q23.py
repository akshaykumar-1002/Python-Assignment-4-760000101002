# Write a Python program to create a function to calculate the average of a list of numbers.

def average(a): return sum(a)/len(a) if a else None
a=[float(x) for x in input("Numbers: ").split()]
print("Average:",average(a))
