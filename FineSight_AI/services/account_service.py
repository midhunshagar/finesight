from models.account import Account
class AccountService:
    def __init__(self,database_manager):
        self.db=database_manager
        
    def map_row_to_account(self,row):
        return Account(account_id=row["account_id"],
                       account_name=row["account_name"],
                       account_type=row["account_type"],
                       current_balance=row["current_balance"],
                       created_at=row["created_at"])

    def add_account(self,account):
        if not account.account_name.strip():
            raise ValueError("Account Name is empty")
        if account.current_balance<0:
            raise ValueError("Balance invalid")
        self.db.cursor.execute("""
                               INSERT INTO accounts(account_name,account_type,
                               current_balance,created_at) VALUES(?,?,?,?)""",
                               (account.account_name,account.account_type,
                                account.current_balance,account.created_at))
        self.db.connection.commit()
        print("account saved")
    
    def view_account(self):
        self.db.cursor.execute("SELECT * FROM accounts")
        rows=self.db.cursor.fetchall()
        accounts=[]        
        print("\n====Account====")
        for row in rows:
            account=self.map_row_to_account(row)
            accounts.append(account)
        return accounts
        
    def view_account_by_id(self,account_id):
        self.db.cursor.execute("SELECT * FROM accounts WHERE account_id = ?",(account_id,))
        row=self.db.cursor.fetchone()
        if row is None:
            return None
        return self.map_row_to_account(row)
    
    def delete_account(self,account_id):
        account=self.view_account_by_id(account_id)
        if account is not None:
            self.db.cursor.execute("DELETE FROM accounts WHERE account_id = ?",(account_id,))
            self.db.connection.commit()
            return True
        else:
            return False
            
    def update_account(self,account_id,account_name=None,account_type=None,current_balance=None):
        account=self.view_account_by_id(account_id)
        if account is None:
            return None
        if account_name is not None:
            if not account_name.strip():
                raise ValueError("Account name is empty")
            account.account_name=account_name
        if account_type is not None:
            account.account_type=account_type
        if current_balance is not None:
            if current_balance < 0:
                raise ValueError("not valid")
            account.current_balance=current_balance
        self.db.cursor.execute("""UPDATE accounts SET account_name=?,
                               account_type=?,current_balance=? WHERE account_id=?""",
                               (account.account_name,account.account_type,account.current_balance,
                                account.account_id))
        self.db.connection.commit()
        return account
        
        

            