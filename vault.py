import os

with open("password.txt", "r") as file:
    password = file.read().strip()

attempts = 3

with open("balance.txt", "r") as file:
    balance = int(file.read())

# password manager
while True:
    guess = input("Enter Password:")

    # correct guess
    if guess == password:
        print(f"Welcome! Your balance is NGN ₦{balance}")
        break

    else:
        attempts = attempts - 1

        if attempts == 0:
            print("System Locked! Too many incorrect attempts")
            exit()
        else:
            print(f"Wrong Password! You have {attempts} attempts remaining.")

# vault
os.system("clear")
while True:
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit Vault")
    print("5. Change Password")

    # select a choice
    choice = input("Choose from the above (1-5): ")
    if choice == "1":
        os.system("clear")
        print(f"Current Balance: NGN ₦{balance}\n")
    elif choice == "2":
        os.system("clear")
        deposit = input("Enter the desired deposit amount: ₦")
        
        if not deposit.isdigit():
            os.system("clear")
            print("Invalid Input! Enter a positive integer")
            continue
            
        balance = balance + int(deposit)

        # write balance
        with open("balance.txt", "w") as file:
            file.write(str(balance))

        os.system("clear")
        print(f"Transaction Successful! Balance= NGN ₦{balance}\n")
    elif choice == "4":
        os.system("clear")
        print("Vault Locked. Goodbye!")
        break
    elif choice == "3":
        os.system("clear")
        withdraw = input("Enter the desired withdrawal amount: ₦")

        if not withdraw.isdigit():
            os.system("clear")
            print("Invalid Input! Enter a positive integer")
            continue
            
        if int(withdraw) > balance:
            os.system("clear")

            print("Insufficient funds!\n")
        else:
            balance = balance - int(withdraw)

            # write balance
            with open("balance.txt", "w") as file:
                file.write(str(balance))

            os.system("clear")
            print(f"Withdrawal Successful! New balance is NGN ₦{balance}\n")
    elif choice == "5":
        os.system("clear")
        password = input("Enter new password here: \n")
        with open("password.txt", "w") as file:
            file.write(str(password))
        os.system("clear")
        print("Password update successful!\n")

    else:
        print("Invalid Choice! Choose a number from 1 to 5")
    
