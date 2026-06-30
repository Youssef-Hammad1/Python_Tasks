"""
Task No.1 
"""
print("Welcome, It's A Pleasure To See You")
cost = int(input("What Is Your Total Cost?: "))
if cost < 100:
    DISCOUNT = 0
    total = cost
    print(
        f"You Have {DISCOUNT *100:.0f}% Discount Which Is {total * DISCOUNT:.2f},"
        f"So Your Total Cost Is: {cost - (total*DISCOUNT):.2f}"
        )
elif 100 <= cost < 500:
    DISCOUNT = 0.10
    total = cost
    print(
        f"You Have {DISCOUNT *100:.0f}% Discount Which Is {total * DISCOUNT:.2f},"
        f"So Your Total Cost Is: {cost - (total*DISCOUNT):.2f}"
        )
elif cost >= 500:
    DISCOUNT = 0.20
    total = cost
    print(
        f"You Have {DISCOUNT *100:.0f}% Discount Which Is {total * DISCOUNT:.2f},"
        f"So Your Total Cost Is: {cost -(total*DISCOUNT):.2f}"
        )
else:
    print("Sorry, An Error Happened, Try Again")
