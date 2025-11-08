# // 3 Read a person’s name and age and check if they are eligible. Let’s assume eligibility means age ≥ 18.
name = input("Enter your name: ") # Read name from user
age = int(input("Enter your age: ")) # Read age from user and convert to integer

if age >= 18: # Check if age is 18 or older
    print(f"{name}, you are eligible.") # Print eligible message
else: # If age is less than 18
    print(f"{name}, you are not eligible.") # Print not eligible message
