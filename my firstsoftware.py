def calculator(a, b, operation):
    if operation == "+":
        return a + b
    elif operation == "-":
        return a - b
    elif operation == "*":
        return a * b
    elif operation == "/":
        if b == 0:
            return "Cannot divide by zero"
        return a / b
    else:
        return "Invalid operation"

a = float(input("First number: "))
b = float(input("Second number: "))
op = input("Enter +, -, *, /: ")

print(calculator(a, b, op))