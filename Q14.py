# Write a Python program to create a function to find the square and cube of a given number.

def square_cube(n): return n**2,n**3
s,c=square_cube(float(input("Number: ")))
print("Square:",s,"Cube:",c)
