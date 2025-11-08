# //read temprature of 3 city find out hotest and coolest.
# Read temperatures of 3 cities
t1 = float(input("Enter temperature of City 1: "))  # Read temperature of City 1
t2 = float(input("Enter temperature of City 2: "))  # Read temperature of City 2
t3 = float(input("Enter temperature of City 3: "))  # Read temperature of City 3

# Find hottest and coolest
hottest = max(t1, t2, t3) # Find maximum temperature
coolest = min(t1, t2, t3) # Find minimum temperature

print("Hottest temperature:", hottest) # Print hottest temperature
print("Coolest temperature:", coolest) # Print coolest temperature
