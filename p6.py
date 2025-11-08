# //read 3 numbera and determine gretestfrom them . 

# Read three numbers
a = int(input("Enter first number: "))  # Read first number
b = int(input("Enter second number: "))  # Read second number
c = int(input("Enter third number: "))   # Read third number

# Determine the greatest
if a >= b and a >= c: # Check if 'a' is greatest
    print("Greatest number is:", a) # Print if 'a' is greatest
elif b >= a and b >= c: # Check if 'b' is greatest
    print("Greatest number is:", b) # Print if 'b' is greatest
else:
    print("Greatest number is:", c) # Print if 'c' is greatest
# Print the greatest number
# If a is greater than or equal to both b and c, it prints a as the greatest.
# Else if b is greater than or equal to both a and c, it prints b as the greatest.
# Otherwise, it prints c as the greates