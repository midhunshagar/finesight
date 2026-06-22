class Transaction:
    def __init__(self,transaction_id,account_id,transfer_account_id,
                 category_id,amount,transaction_type,payment_method,
                 description,transaction_datetime,balance_after_transaction):
        self.transaction_id=transaction_id
        self.account_id=account_id
        self.transfer_account_id=transfer_account_id
        self.category_id=category_id
        self.amount=amount
        self.transaction_type=transaction_type
        self.payment_method=payment_method
        self.description=description
        self.transaction_datetime=transaction_datetime
        self.balance_after_transaction=balance_after_transaction

    def display(self):
        print("===Transaction Details")
        print(f"Transaction ID: {self.transaction_id}")
        print(f"Account ID: {self.account_id}")
        print(f"transfer Account ID: {self.transfer_account_id}")
        print(f"Category ID: {self.category_id}")
        print(f"Amount: {self.amount}")
        print(f"Transaction Type: {self.transaction_type}")
        print(f"Payment Method: {self.payment_method}")
        print(f"Description: {self.description}")
        print(f"Transaction Date/Time: {self.transaction_datetime}")
        print(f"Balance : {self.balance_after_transaction}")

