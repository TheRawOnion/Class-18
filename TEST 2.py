def add(a, b):
    return a + b
def subtract(a, b):
    return a - b
def multiply(a, b):
    return a * b
def divide(a, b):
    return a / b
try:
    operate = input("Enter your operation(Add/Subtract/Multiply/Divide): ")
    num1 = int(input("Enter your first number: "))
    num2 = int(input("Enter your second number: "))
    if operate == "Add":
        print(add(num1, num2))
    elif operate == "Subtract":
        print(subtract(num1, num2))
    elif operate == "Multiply":
        print(multiply(num1, num2))
    elif operate == "Divide":
        print(divide(num1, num2))
    else:
        print("Thats not an operation!!!")
except ValueError:
    print("Thats not a number!")
except ZeroDivisionError:
    print("You cant divide by zero.")