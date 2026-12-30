Balance = 10000

while True:

    print("\n=====ATM MENU=====")
    print("1.Check Balance")
    print("2.Deposite money")
    print("3.withdraw money")
    print("4.Exit")

    choice = int(input("enter your choice:-"))

    if choice == 1:
        print("Available Balance:",Balance)

    elif choice == 2:
        deposite = float(input("Enter deposite amount:"))

        if deposite > 0:
            Balance += deposite
            print("Money deposite successfully")
            print("Current Balance",Balance)
        else:
            print("Enter a valid amount")

    elif choice == 3:
        withdraw = float(input("enter withdraw ammount:"))

        if withdraw <= 0:
            print("please enter a valid amount")
        elif withdraw > Balance:
            print("Insufficient Balance")
        else:
            Balance -= withdraw
            print("Withdrawal Successful!")
            print("Remaining Balance:", Balance)

    elif choice == 4:
        print("Thank you for using ATM!")
        break
