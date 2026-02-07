import random
import os

print("=== Eazy Advanced Test (Phase 7) ===")
print("1. Testing Else Clause")
age = 15
if age >= 18:
    print("You are an adult")
else:
    print("You are NOT an adult")
print("")
print("2. Testing While Loop & Comparisons")
x = 1
while x <= 5:
    print("Number:", x)
    x = (x + 1)
print("")
print("3. Testing Different From")
secret = "apple"
guess = "orange"
if guess != secret:
    print("Safe! Guess is DIFFERENT FROM secret.")
else:
    print("Error! Guess should be different.")
print("")
print("=== Phase 7 Tests Complete ===")