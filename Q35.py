# Write a Python program to create a function that returns both the sum and product of two numbers.

def calculate(a,b): return a+b,a*b
x,y=map(float,input("Enter two numbers: ").split())
s,p=calculate(x,y)
print("Sum:",s,"Product:",p)
