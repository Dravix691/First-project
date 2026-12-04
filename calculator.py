
operation = input("Choose an operation (+, -, * or /): ")

number1 = input("Enter the first number: ")
number2 = input("Enter the second number: ")

number1 = int(number1)
number2 = int(number2)

if operation == "+":
    result = number1 + number2
    print("Addition result:", result)

elif operation == "-":
    result = number1 - number2
    print("Subtraction result:", result)

elif operation == "*":
    result = number1 * number2
    print("Multiplication result:", result)

elif operation == "/":
    if number2 != 0:
        result = number1 / number2
        print("Division result:", result)
    else:
        print("You cannot divide by zero!")

else:
    print("Unknown operation!")
