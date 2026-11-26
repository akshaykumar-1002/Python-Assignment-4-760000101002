# Write a Python program to create a user-defined module for student marks calculation and use it in another Python program.

import student_marks
marks=[float(x) for x in input("Enter marks (each out of 100): ").split()]
print("Total:",student_marks.total(marks))
print("Average:",student_marks.average(marks))
print("Percentage:",student_marks.percentage(marks))
