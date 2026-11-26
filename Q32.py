# Write a Python program to create a function to demonstrate variable-length arguments using *args.

def add_all(*args): return sum(args)
print("Sum:",add_all(10,20,30,40))
