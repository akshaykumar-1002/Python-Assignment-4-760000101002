# Write a Python program to create a function that accepts a string and returns the number of uppercase and lowercase characters.

def count_case(s):
    return sum(c.isupper() for c in s),sum(c.islower() for c in s)
u,l=count_case(input("String: "))
print("Uppercase:",u,"Lowercase:",l)
