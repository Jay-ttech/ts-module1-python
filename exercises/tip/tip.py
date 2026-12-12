# Ask for the meal cost and a tip percentage

dollar_to_float = float(input("Enter the meal cost: "))
percent_to_float = float(input("Enter the tip percentage: "))

# Calculate the tip cost

tip = dollar_to_float * percent_to_float / 100
print(f"leave {tip:.2f}")