# Write a Python program to create a function to check whether a number is prime.

def prime(n):
    if n<2: return False
    for i in range(2,int(n**0.5)+1):
        if n%i==0: return False
    return True
n=int(input("Integer: "))
print("Prime" if prime(n) else "Not prime")
