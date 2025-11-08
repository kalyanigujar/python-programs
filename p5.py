# //To convert temperature from Fahrenheit to centigrade. 
max_speed = float(input("Enter the maximum speed of the motorbike (km/h): ")) # Maximum speed in km/h
distance = float(input("Enter the distance to travel (km): "))  # Distance in km
fuel_efficiency = float(input("Enter the average fuel consumption of the bike (km per liter): "))  # Fuel efficiency in km/liter"))

if max_speed > 0 and fuel_efficiency > 0: # Ensure speed and fuel efficiency are positive to avoid division by zero
    time = distance / max_speed # Time = Distance / Speed
    fuel_needed = distance / fuel_efficiency # Fuel needed = Distance / Fuel Efficiency
    print(f"\nTime required to travel {distance} km at {max_speed} km/h is {time:.2f} hours.") # Display time with 2 decimal places
    print(f"Fuel needed to travel {distance} km with {fuel_efficiency} km/l efficiency is {fuel_needed:.2f} liters.") # Display fuel needed with 2 decimal places
else:
    print("Speed and fuel efficiency must be greater than 0.") # Handle invalid input
