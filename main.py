transaction =[]
import function as fd
while True:
    print("1.Check Balance")
    print("2.Deposit Money")
    print("3.Withdraw Money")
    print("4.Transaction History")
    print("5.Exit")
    
    choice = input("Enter what you want to check: ") 

    if choice == "1":
        fd.check_balance()

    elif choice == "2":
        fd.deposit_money() 

    elif choice == "3":
        fd.withdraw_money()

    elif choice == "4":
        fd.transaction_history()

    elif choice == "5":
        print("Program terminated safely")
        break

    else:
        print("Invalid choice")    