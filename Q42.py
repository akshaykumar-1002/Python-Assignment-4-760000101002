# Write a Python program to create a module containing functions for addition, subtraction, multiplication and division.

import calculator_module
a,b=map(float,input("Enter two numbers: ").split())
print("Add:",calculator_module.add(a,b))
print("Subtract:",calculator_module.subtract(a,b))
print("Multiply:",calculator_module.multiply(a,b))
print("Divide:",calculator_module.divide(a,b) if b else "Cannot divide by zero")
