# ATM

# Case Study 6: ATM Transaction Sequence Simulation

## 1. Problem Statement

Develop a Python program to simulate ATM transactions by processing
deposits and withdrawals, maintaining the account balance, enforcing
withdrawal limits, rejecting invalid transactions, and generating
a transaction summary.

## 2. Objectives

- Accept the initial account balance.
- Process deposits and withdrawals.
- Maintain the updated account balance.
- Enforce withdrawal limits.
- Reject invalid transactions.
- Display successful and rejected transactions.
- Generate a final transaction summary.

## 3. Assumptions

- Initial balance must be zero or greater.
- Minimum transaction amount is ₹100.
- Maximum withdrawal per transaction is ₹10,000.
- Deposits must be at least ₹100.
- Withdrawals cannot exceed the available balance.
- D represents Deposit and W represents Withdrawal.

## 4. Algorithm

1. Start the program.
2. Enter the initial account balance.
3. Enter the number of transactions.
4. Read the transaction type and amount.
5. Validate the transaction amount.
6. If the transaction is a deposit, add the amount to the balance.
7. If it is a withdrawal, check the withdrawal limit and available balance.
8. Reject invalid transactions.
9. Update the balance and transaction history.
10. Display the transaction summary.
11. Stop the program.

## 5. Python Concepts Used

- Variables and data types
- Conditional statements
- For loops
- Functions
- Lists
- Arithmetic operations
- Input validation

## 6. Source Code

File name: `atm_transaction.py`

## 7. Test Cases

| Test | Input | Expected Result |
|---|---|---|
| 1 | Deposit ₹2,000 | Successful |
| 2 | Withdraw ₹1,000 | Successful |
| 3 | Withdraw ₹12,000 | Rejected: Limit exceeded |
| 4 | Withdraw more than balance | Rejected: Insufficient balance |
| 5 | Deposit ₹50 | Rejected: Minimum amount |

## 8. Sample Output

Successful transactions: 2

Rejected transactions: 2

Total deposits: ₹2000.00

Total withdrawals: ₹1000.00

Final balance: ₹6000.00

## 9. Conclusion

The ATM Transaction Sequence Simulation demonstrates the practical
use of Python programming concepts. It processes deposits and
withdrawals, validates transactions, maintains account balance,
and generates a transaction summary.
