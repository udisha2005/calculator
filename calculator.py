# Basic Calculator in Python

# Step 1: Take first number
num1 = float(input("Enter first number: "))

# Step 2: Take operator
operator = input("Enter operator (+, -, *, /): ")

# Step 3: Take second number
num2 = float(input("Enter second number: "))

# Step 4: Perform calculation

if operator == "+":
    result = num1 + num2
    print("Result =", result)

elif operator == "-":
    result = num1 - num2
    print("Result =", result)

elif operator == "*":
    result = num1 * num2
    print("Result =", result)

elif operator == "/":
    
    # Avoid division by zero
    if num2 != 0:
        result = num1 / num2
        print("Result =", result)
    else:
        print("Error! Division by zero.")

else:
    print("Invalid operator")