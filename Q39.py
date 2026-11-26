# Write a Python program to demonstrate how to modify a global variable inside a function using the global keyword.

count=10
def update():
    global count
    count+=5
update()
print("Updated global value:",count)
