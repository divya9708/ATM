
def atm_simulation():
    balance = float(input("Enter initial balance: ₹"))

    if balance < 0:
        print("Invalid initial balance.")
        return

    transaction_count = int(input("Enter number of transactions: "))

    if transaction_count < 0:
        print("Invalid number of transactions.")
        return

    min_amount = 100
    max_withdrawal = 10000

    successful = 0
    rejected = 0
    total_deposits = 0
    total_withdrawals = 0

    history = []

    for i in range(transaction_count):
        print(f"\nTransaction {i + 1}")
        transaction_type = input(
            "Enter D for Deposit or W for Withdrawal: "
        ).strip().upper()

        try:
            amount = float(input("Enter amount: ₹"))
        except ValueError:
            print("Rejected: Invalid amount.")
            rejected += 1
            history.append("Invalid amount entered")
            continue

        if amount < min_amount:
            print("Rejected: Minimum transaction is ₹100.")
            rejected += 1
            history.append("Rejected - minimum amount")
        
        elif transaction_type == "D":
            balance += amount
            total_deposits += amount
            successful += 1
            print("Deposit successful.")

            history.append(f"Deposit: ₹{amount:.2f}")

        elif transaction_type == "W":
            if amount > max_withdrawal:
                print("Rejected: Withdrawal limit is ₹10,000.")
                rejected += 1
                history.append("Rejected - withdrawal limit")

            elif amount > balance:
                print("Rejected: Insufficient balance.")
                rejected += 1
                history.append("Rejected - insufficient balance")

            else:
                balance -= amount
                total_withdrawals += amount
                successful += 1
                print("Withdrawal successful.")

                history.append(f"Withdrawal: ₹{amount:.2f}")

        else:
            print("Rejected: Invalid transaction type.")
            rejected += 1
            history.append("Rejected - invalid transaction type")

        print(f"Current balance: ₹{balance:.2f}")

    print("\n========== ATM TRANSACTION SUMMARY ==========")
    print(f"Successful transactions: {successful}")
    print(f"Rejected transactions: {rejected}")
    print(f"Total deposits: ₹{total_deposits:.2f}")
    print(f"Total withdrawals: ₹{total_withdrawals:.2f}")
    print(f"Final balance: ₹{balance:.2f}")

    print("\nTransaction History:")
    for item in history:
        print("-", item)


atm_simulation()
