# Write a Python program to create a function to check whether a string is a palindrome.

def palindrome(s):
    s=s.replace(" ","").lower()
    return s==s[::-1]
s=input("String: ")
print("Palindrome" if palindrome(s) else "Not palindrome")
