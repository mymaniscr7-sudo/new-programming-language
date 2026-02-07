import random
import os

print("Welcome to Eazy!")
name = input("What is your name?" + ' ')
try:
    if '.' in name:
        name = float(name)
    else:
        name = int(name)
except:
    pass
print("Hello", name)
age = 20
print("My age is", age)
next_age = (age + 1)
print("Next year I will be", next_age)
double_age = (age * 2)
print("Double my age is", double_age)