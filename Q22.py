# Write a Python program to create a function to find the largest element in a list.

def largest(a): return max(a) if a else None
a=[float(x) for x in input("Numbers: ").split()]
print("Largest:",largest(a))
