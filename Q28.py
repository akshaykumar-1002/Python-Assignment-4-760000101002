# Write a Python program to create a function to calculate simple interest using arguments and a return statement.

def simple_interest(p,r,t): return p*r*t/100
p=float(input("Principal: ")); r=float(input("Rate: ")); t=float(input("Time: "))
print("Simple interest:",simple_interest(p,r,t))
