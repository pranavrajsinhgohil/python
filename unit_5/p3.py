'''3. Write a program to define and raise user-
defined exceptions.'''

class AgeError(Exception):
    pass

try:
    age = int(input("Enter your age: "))

    if age < 18:
        raise AgeError("Age must be 18 or above")

    print("Eligible to vote")

except AgeError as e:
    print("Exception:", e)