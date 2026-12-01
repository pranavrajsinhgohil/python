'''1. Write a program to demonstrate different types
of errors and exceptions in Python.'''

# 1. Syntax Error (uncomment to see error)
# print("Hello"

# 2. Name Error
try:
    print(x)
except NameError:
    print("Name Error: Variable is not defined")

# 3. Type Error
try:
    print("Hello" + 10)
except TypeError:
    print("Type Error: Invalid data types")

# 4. Value Error
try:
    num = int("abc")
except ValueError:
    print("Value Error: Invalid value")

# 5. Zero Division Error
try:
    print(10 / 0)
except ZeroDivisionError:
    print("Zero Division Error: Cannot divide by zero")

# 6. Index Error
try:
    a = [10, 20, 30]
    print(a[5])
except IndexError:
    print("Index Error: Index out of range")