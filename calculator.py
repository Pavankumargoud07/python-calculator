# Simple Calculator Project

print("===== Python Calculator =====")

while True:

    # Taking user input
    num1 = float(input("Enter first number: "))
    operator = input("Enter operator (+, -, *, /): ")
    num2 = float(input("Enter second number: "))

    # Performing operations
    if operator == "+":
        print("Result:", num1 + num2)

    elif operator == "-":
        print("Result:", num1 - num2)

    elif operator == "*":
        print("Result:", num1 * num2)

    elif operator == "/":
        if num2 != 0:
            print("Result:", num1 / num2)
        else:
            print("Cannot divide by zero!")

    else:
        print("Invalid operator!")

    # Continue or stop
    choice = input("Do you want to calculate again? (yes/no): ")

    if choice.lower() != "yes":
        print("Calculator Closed.")
        break