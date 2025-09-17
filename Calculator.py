# Simple Basic Calculator

def calculate(num1, num2, operation):
    """Perform calculation based on the operation."""
    if operation == '+':
        return num1 + num2
    elif operation == '-':
        return num1 - num2
    elif operation == '*':
        return num1 * num2
    elif operation == '/':
        if num2 != 0:
            return num1 / num2
        else:
            return "Error: Division by zero!"
    else:
        return "Invalid operation!"

def main():
    print("=== Simple Calculator ===\n")
    
    try:
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second number: "))
    except ValueError:
        print("⚠️ Please enter valid numbers!")
        return
    
    operation = input("Enter operation (+, -, *, /): ").strip()
    
    result = calculate(num1, num2, operation)
    
    if isinstance(result, float):
        print(f"\nResult: {num1} {operation} {num2} = {result}")
    else:
        print(result)

if __name__ == "__main__":
    main()
