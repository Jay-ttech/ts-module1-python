# Reward for greeting

# Ask user for greeting
greeting = input("Enter greeting: ").lower().strip()
if greeting.startswith("hello"):
    print("You get $0")
elif greeting.startswith("h"):
    print("You get $20")
else:
    print("You get $100")