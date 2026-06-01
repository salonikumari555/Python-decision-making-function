#  ATM withdrawal validation
withdrawal_amount = int(input("Enter the amount to withdraw: "))
account_balance = 1000   
if withdrawal_amount > account_balance:
    print("Insufficient funds. Withdrawal denied.")
else:
    account_balance -= withdrawal_amount
    print("Withdrawal successful. Remaining balance:", account_balance)
    