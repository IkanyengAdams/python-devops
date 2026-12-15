import sys
import os

def addition(num1, num2):
    add = num1 + num2
    return add

def subtration(num1, num2):
    sub = num1 - num2
    return sub

def multiplication(num1, num2):
    mul = num1 * num2
    return mul

num1 = float(sys.argv[1])
operation = sys.argv[2]
num2 = float(sys.argv[3])

if operation == "addition":
    output = addition(num1, num2)
    print(output)

print(os.getenv("password"))

print(os.getenv("apitoken"))

# $ python -m venv project-abc => creates a virtual environment named project-abc

# source project-abc/bin/activate => activates the virtual environment on Linux or macOS