# Write a Python program to create a function that accepts a list as an argument and returns its largest element.

def largest(values): return max(values) if values else None
a=[float(x) for x in input("Numbers: ").split()]
print("Largest:",largest(a))
