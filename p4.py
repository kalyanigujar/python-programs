# Read total distance to be travel by biker with the maximum speed 50 km / Hr and average fuel consumption 45 km/liter. Compute total time and fuel required to cover the given distance. 
max_speed = float(input("Enter the maximum speed of the motorbike (km/h): ")) # Maximum speed in km/h
distance = float(input("Enter the distance to travel (km): ")) 

if max_speed > 0: # Ensure speed is positive to avoid division by zero
    time = distance / max_speed # Time = Distance / Speed
    print(f"Time required to travel {distance} km at {max_speed} km/h is {time:.2f} hours.") # Display time with 2 decimal places
else:    
    print("Speed must be greater than 0.")  # Handle invalid speed input
