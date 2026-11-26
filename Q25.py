# Write a Python program to create a function to find the length of a string without using the len() function.

def length(s):
    count=0
    for ch in s: count+=1
    return count
print("Length:",length(input("String: ")))
