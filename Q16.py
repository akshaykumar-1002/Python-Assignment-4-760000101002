# Write a Python program to create a function to find the greatest among three numbers.

def greatest(a,b,c): return max(a,b,c)
x,y,z=map(float,input("Enter three numbers: ").split())
print("Greatest:",greatest(x,y,z))
