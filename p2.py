# 2 Program of C language to print name & details.
num1 = float(input("Enter first number: "))  # Read first number from user
num2 = float(input("Enter second number: "))  # Read second number from user

print("\nResults:")  # Print heading for results
print(f"Addition: {num1} + {num2} = {num1 + num2}") # Print addition result
print(f"Subtraction: {num1} - {num2} = {num1 - num2}")  # Print subtraction result
print(f"Multiplication: {num1} * {num2} = {num1 * num2}") # Print multiplication result

if num2 != 0: # Check if second number is not zero to avoid division by zero
    print(f"Division: {num1} / {num2} = {num1 / num2}") # Print division result
    print(f"Modulus: {num1} % {num2} = {num1 % num2}") # Print modulus result
else:
    print("Division: Not possible (division by zero)") # Handle division by zero case
    print("Modulus: Not possible (division by zero)") # Handle modulus by zero case

print(f"Power: {num1} ^ {num2} = {num1 ** num2}") # Print exponentiation result
