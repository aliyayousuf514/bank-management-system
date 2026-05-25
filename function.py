transaction = []
def check_balance():
    balance = int(input("Enter your amount: "))

    file = open("balance.txt","w")
    file.write(str(balance))
    file.close()

    print("Current Balance:")

def deposit_money():
    amount = int(input("Enter amount to deposit: "))

    try:
        with open("balance.txt", "r") as file:
            balance = int(file.read())
    except:
        balance = 0

    balance += amount

    with open("balance.txt", "w") as file:
        file.write(str(balance))

    with open("transaction.txt", "a") as file:
        file.write(f"Deposited: {amount}\n")

    print("Deposit Successful")
    print("Current Balance:", balance)
 
def withdraw_money():
    amount = int(input("Enter amount to withdraw: "))

    try:
        with open("balance.txt", "r") as file:
            balance = int(file.read())
    except:
        balance = 0

    if amount > balance:
        print("Insufficient Balance")
    else:
        balance -= amount

        with open("balance.txt", "w") as file:
            file.write(str(balance))

        with open("transactions.txt", "a") as file:
            file.write(f"Withdrawn: {amount}\n")

        print("Withdrawal Successful")
        print("Current Balance:", balance)

def transaction_history():
    try:
        with open("transactions.txt", "r") as file:
            history = file.read()

            if history:
                print("\nTransaction History:")
                print(history)
            else:
                print("No transactions found")

    except:
        print("No transaction history available")        
