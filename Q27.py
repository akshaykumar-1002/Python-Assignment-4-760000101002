# Write a Python program to create a function that accepts three numbers and returns the greatest number.

def greatest(a,b,c): return max(a,b,c)
x,y,z=map(float,input("Enter three numbers: ").split())
print("Greatest:",greatest(x,y,z))
