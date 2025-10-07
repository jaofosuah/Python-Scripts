# Simple Command-Line Calculator

def calculate(num1, operator, num2):
    if operator == '+':
        return num1 + num2
    elif operator == '-':
        return num1 - num2
    elif operator == '*':
        return num1 * num2
    elif operator == '/':
        return num1 / num2 if num2 != 0 else "Error: Division by zero!"
    else:
        return "Error: Invalid operator!"

def main():
    print("Simple Calculator (use +, -, *, /)")
    try:
        num1 = float(input("Enter first number: "))
        operator = input("Enter operator: ")
        num2 = float(input("Enter second number: "))
        result = calculate(num1, operator, num2)
        print(f"Result: {result}")
    except ValueError:
        print("Error: Please enter valid numbers!")

if __name__ == "__main__":
    main()
