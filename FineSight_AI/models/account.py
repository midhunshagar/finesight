class Account:
    def __init__(self,account_id,account_name,account_type,current_balance,created_at):
        self.account_id=account_id
        self.account_name=account_name
        self.account_type=account_type
        self.current_balance=current_balance
        self.created_at=created_at
    def display(self):
        print("\nAccount Details:")
        
        print(f"ID: {self.account_id}")
        print(f"Name: {self.account_name}")
        print(f"Type: {self.account_type}")
        print(f"Balance: {self.current_balance}")
        print(f"Created At: {self.created_at}")
    