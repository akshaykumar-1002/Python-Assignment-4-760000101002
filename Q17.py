# Write a Python program to create a function to calculate the factorial of a number.

def factorial(n):
    result=1
    for i in range(1,n+1): result*=i
    return result
n=int(input("Non-negative integer: "))
print("Factorial:",factorial(n) if n>=0 else "Not defined")
