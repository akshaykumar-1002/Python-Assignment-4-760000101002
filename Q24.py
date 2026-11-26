# Write a Python program to create a function to count vowels in a given string.

def vowels(s): 
    return sum(ch.lower() in "aeiou" for ch in s)
print("Vowels:",vowels(input("String: ")))
