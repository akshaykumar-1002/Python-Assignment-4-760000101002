# Write a Python program to create a simple user-defined package containing two modules and import functions from both modules.

from student_package.addition import add
from student_package.multiplication import multiply
a,b=map(float,input("Enter two numbers: ").split())
print("Addition:",add(a,b))
print("Multiplication:",multiply(a,b))
