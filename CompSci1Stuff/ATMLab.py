# ATM lab
# Jahkeem pianhki
# 10/1/2026

import random
bal = random.randint(10, 10001)

print(f'''welcome to eggworker0th's bank. The commands are:
check to check balance
deposit to add money
withdraw to take money
and exit to leave the "app."

your balance is {bal} dollars. ''')
withdraws = 0
deposits = 0
mony_gaind = 0
mony_lost = 0

while True:
    choice = input("\nenter a command (check, deposit, withdraw, exit): ").strip().lower()

    if choice == "check":
        print(f"your current balance is ${bal}.")

    elif choice == "deposit":
        deposits += 1
        amount_str = input("enter the amount to deposit: ")
        if amount_str.isdigit():
            amount = int(amount_str)
            mony_gaind += amount
            if amount > 0:
                bal += amount
                print(f"${amount} deposited successfully. new balance: ${bal}.")
            else:
                print("error: deposit amount must be greater than zero.")
        else:
            print("error: invalid amount. please enter a whole number.")

    elif choice == "withdraw":
        withdraws += 1
        amount_str = input("enter the amount to withdraw: ")
        if amount_str.isdigit():
            amount = int(amount_str)
            mony_lost -= amount
            if amount <= 0:
                print("error: withdrawal amount must be greater than zero.")
            elif amount > bal:
                print(f"error: insufficient funds. you only have ${bal} available.")
            else:
                bal -= amount
                print(f"${amount} withdrawn successfully. remaining balance: ${bal}.")
        else:
            print("error: invalid amount. please enter a whole number.")

    elif choice == "exit":
        print(f'''-------------TRANSACTION HISTORY______________
withdraws: {withdraws}
deposits: {deposits}
total: {mony_gaind + mony_lost}
----------------------------------------------''')
        print("thank you for using eggworker0th's bank. goodbye!")
        break

    else:
        print("error: invalid command. please type check, deposit, withdraw, or exit.")
