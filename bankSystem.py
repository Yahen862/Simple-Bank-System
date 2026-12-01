

def show_balance():
    global balance
    print(f"Your current balance is: ${balance}")
    choice = input("\n 1. Show Balance \n 2. Deposit \n 3. Withdraw \n 4. Exit \n Enter your choice(1-4) :  ")
    match choice:
        case "1":
            show_balance()
        case "2":
            deposit()
        case "3":
            withdraw()
        case "4":
            global is_logged_in
            is_logged_in = False
            print("Logged out successfully.")
        case _:
            print("Invalid choice. Please try again.")
       

def deposit():
    global balance
    amount = float(input("Enter the amount to deposit: $"))
    balance += amount
    print(f"${amount} has been deposited successfully.")
    show_balance()


def withdraw():
    global balance
    amount = float(input("Enter the amount to withdraw: $"))
    if amount <= balance and amount > 0:
        balance -= amount
        print(f"${amount} has been withdrawn successfully.")
    show_balance()

balance = 100
is_logged_in = True

while is_logged_in:
    print("\nWelcome to the Bank System\n")
    print("1. Show Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")

    choice = input("Enter your choice(1-4) :  ")

    if choice == "1":
        show_balance()
    elif choice == "2":
        deposit()
    elif choice == "3":
        withdraw()
    elif choice == "4":
        is_logged_in = False
        print("Logged out successfully.")
    else:
        print("Invalid choice. Please try again.")