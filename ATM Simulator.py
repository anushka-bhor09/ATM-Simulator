balance=10000
choice=0
while choice!=4:
    print("Welcome to ATM")
    print("1.Check Balance")
    print("2.Deposit")
    print("3.Withdraw")
    print("4.Exit")
    choice = int(input("Enter your choice: "))

    if choice==1:
        print("Your balance is:", balance)  
    elif choice==2:
        amount = float(input("Enter amount to deposit: "))
        balance =balance + amount
        print("Amount deposited:", amount)
        print("New balance:", balance)      
    elif choice==3:
        amount = float(input("Enter amount to withdraw: "))
        if amount > balance:
            print("Insufficient balance")
        else:
            balance = balance - amount
            print("Amount withdrawn:", amount)
            print("New balance:", balance)
    elif choice==4:
        print("Thank you for using the ATM. Goodbye!")  