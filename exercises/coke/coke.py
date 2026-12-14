# get user to pay drink cost and print change owed

cost = 50
coins_accepted = 25, 10, 5
amount_paid = 0

# Ask user for coin
while amount_paid < cost:
    coin = int(input(f"Please insert {coins_accepted} cents: "))
    if coin in coins_accepted:
        amount_paid += coin
        amount_due = cost - amount_paid
        if amount_paid < cost:
            print(f"{amount_paid} cents paid, {amount_due} cents due\n")
        elif amount_paid > cost:
            change = amount_paid - cost  
            print(f"Payment complete, your change is {change} cents")
        else:
            print("Payment complete")        
    else:
        print(f"Invalid coin\n")
        
    