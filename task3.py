"""
Task No.3
"""
CORRECT_PIN = 1234
current_balance = 5000

user_pin = int(input("Hello Sir, Enter Your PIN: "))
if user_pin == CORRECT_PIN:
    operation = input("Choose An Option:\n1.withdraw \n2.Check Balance\n=> ").strip().lower()
    if operation in ("withdraw", "1"):
        withdraw_amount = int(input("Enter The Amount You Want To Whithdraw: ").strip())
        if withdraw_amount <= current_balance:
            current_balance -= withdraw_amount
            print(f"Transaction Accepted Your Current Balance Is: {current_balance:.2f}")
        else:
            print("Sorry, Your Balance Is Not Enough")
    elif operation in ("check balance", "2"):
        print(f"Your Current Balance Is {current_balance:.2f}")
    else:
        print("Wrong Operation, Tyr Again.")
else:
    print("Sorry, Transaction Rejected.")
