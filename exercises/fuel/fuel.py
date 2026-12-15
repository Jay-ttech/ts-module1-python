# To check fuel level by the percentage of a fraction

# Ask for a fraction
while True:
    try:
         num = int(input("Enter numerator: "))
         denom = int(input("Enter denominator: "))
         fraction = num / denom 
         percentage = int(fraction * 100)
         break
    
    except ValueError:
    
     print("Invalid, enter only integer number")
    
    except ZeroDivisionError:
        print("Cannot divide by Zero (0), try another integer number")
    
 # Print fuel level
 
fuel_level = percentage
if fuel_level <= 1:
    print("Fuel level: E")
elif fuel_level >= 99:
    print("Fuel level: F")
else:
    print(f"(fuel level: {fuel_level}%)")
    
    

    
