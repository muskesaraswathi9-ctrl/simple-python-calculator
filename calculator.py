
print("=================================")
print("      SIMPLE CALCULATOR")
print("=================================")
print("1. Addition (+)")
print("2. Subtraction (-)")
print("3. Multiplication (*)")
print("4. Division (/)")
print("=================================")

# Take user choice
choice = input("Enter your choice (1/2/3/4): ")

# Take numbers from user
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

# Perform operation
if choice == '1':
    result = num1 + num2
    print("\nResult =", result)

elif choice == '2':
    result = num1 - num2
    print("\nResult =", result)

elif choice == '3':
    result = num1 * num2
    print("\nResult =", result)

elif choice == '4':
    if num2 != 0:
        result = num1 / num2
        print("\nResult =", result)
    else:
        print("\nError! Division by zero is not allowed.")

else:
    print("\nInvalid choice! Please select 1, 2, 3, or 4.")

print("\nThank you for using the calculator!")