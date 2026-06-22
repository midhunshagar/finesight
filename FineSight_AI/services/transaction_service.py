import sqlite3
from datetime import datetime
from models.transaction import Transaction
class transactionService:
    def __init__(self,database_manager,account_service,category_service):
        self.db=database_manager
        self.account_service=account_service
        self.category_service=category_service
    
    def map_row_to_transaction(self,row):
        return Transaction(transaction_id=row["transaction_id"],
                           account_id=row["account_id"],
                           transfer_account_id=row["transfer_account_id"],
                           category_id=row["category_id"],
                           amount=row["amount"],
                           transaction_type=row["transaction_type"],
                           payment_method=row["payment_method"],
                           description=row["description"],
                           transaction_datetime=row["transaction_datetime"],
                           balance_after_transaction=row["balance_after_transaction"])
    
    def add_transaction(self):
        #account id selection and verification
        accounts=self.account_service.view_account()
        if not accounts:
            print("no account present")
            return None
        print("\navailable account")
        for account in accounts:
            print(f"{account.account_id}. {account.account_name}")
        account_id=int(input("select the account: "))
        selected_account=self.account_service.view_account_by_id(account_id)
        if not selected_account:
            print("select vaild account")
            return None
        #category id selection and verification
        categories=self.category_service.view_category()
        if not categories:
            print("category empty")
            return None
        print("categories")
        for category in categories:
            print(f"{category.category_id}. {category.category_name}")
        category_id=int(input("select the category: "))
        selected_category=self.category_service.view_category_by_id(category_id)
        if not selected_category:
            print("select vaild category")
            return None
        #getting data from user
        amount=float(input("Enter the amount: "))
        if amount <=0:
            print("Enter amount more than 0")
            return None
        transaction_type=input("Enter the Type (EXPENSE/INCOME): ").upper().strip()
        if transaction_type not in ["EXPENSE","INCOME"]:
            print("Invalid Type")
            return None
        payment_method=input("Enter payment method: ").upper().strip()
        description=input("description: ").strip()
        transaction_date=datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        #setting the balance based on transaction type
        current_balance=selected_account.current_balance
        if transaction_type == "EXPENSE":
            if amount > current_balance:
                print("Insuffiecent balance")
                return None
            balance=(current_balance-amount) 
        else:
            balance=(current_balance+amount)
        #inserting data to table
        self.db.cursor.execute("INSERT INTO transactions (account_id,transfer_account_id,category_id,amount,transaction_type,payment_method,description,transaction_datetime,balance_after_transaction) VALUES (?,?,?,?,?,?,?,?,?)",
                               (account_id,None,category_id,amount,transaction_type,
                                payment_method,description,transaction_date,balance))
        transaction_id=self.db.cursor.lastrowid
        #updating the balance in account
        self.db.cursor.execute("UPDATE accounts set current_balance =? WHERE account_id =?",
                               (balance,account_id))
        #commit all the changes
        self.db.connection.commit()
        return Transaction(transaction_id=transaction_id,
                           account_id=account_id,
                           transfer_account_id=None,
                           category_id=category_id,
                           amount=amount,
                           transaction_type=transaction_type,
                           payment_method=payment_method,
                           description=description,
                           transaction_datetime=transaction_date,
                           balance_after_transaction=balance)
    
    def view_transaction(self):
        self.db.cursor.execute("SELECT * FROM transactions")
        rows = self.db.cursor.fetchall()
        if not rows:
            return []
        view = []
        for row in rows:
            view.append(self.map_row_to_transaction(row))
        return view
    
    def view_transaction_by_id(self,transaction_id):
        self.db.cursor.execute("SELECT * FROM transactions WHERE transaction_id=?",(transaction_id,))
        row=self.db.cursor.fetchone()
        if not row:
            raise ValueError("no id found")
        else:
            return self.map_row_to_transaction(row)

    def delete_transaction(self,transaction_id):
        id=self.view_transaction_by_id(transaction_id)
        if not id:
            raise ValueError("no id present")
        else:
            self.db.cursor.execute("DELETE FROM transactions WHERE transaction_id =?",(transaction_id,))
            self.db.connection.commit()
            return True
        
    def transfer_money(self):
        #select account
        account=self.account_service.view_account()
        if not account:
            print("no account found")
            return None
        print("account details")
        for accounts in account:
            print(f"{accounts.account_id}. {accounts.account_name}")
        account_id=int(input("enter account: "))
        selected_account_id=self.account_service.view_account_by_id(account_id)
        if not selected_account_id:
            raise ValueError("invalid account")
        #select transfer account id
        transfer_account=int(input("enter account: "))
        selected_transfer_account_id=self.account_service.view_account_by_id(transfer_account)
        if not selected_transfer_account_id:
            raise ValueError("invalid account")
        #cross check
        if account_id == transfer_account:
            raise ValueError("same account cant be transfered")
        #get amount
        amount=float(input("enter amount: "))
        if amount <= 0:
            raise ValueError("enter valid amount")
        if amount > selected_account_id.current_balance:
            raise ValueError("insufficient balance")
        #amount add
        account_balance=(selected_account_id.current_balance-amount)
        transfer_balance=(selected_transfer_account_id.current_balance+amount)
        transaction_date=datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        #update
        self.db.cursor.execute("UPDATE accounts SET current_balance=? WHERE account_id=?",
                               (account_balance,account_id))
        self.db.cursor.execute("UPDATE accounts SET current_balance=? WHERE account_id=?",
                               (transfer_balance,transfer_account))
        #isertiion in transaction
        self.db.cursor.execute("""INSERT INTO transactions(account_id,
                               transfer_account_id,category_id,amount,transaction_type,payment_method,
                               description,transaction_datetime,balance_after_transaction)
                               VALUES (?,?,?,?,?,?,?,?,?)""",
                               (account_id,transfer_account,None,amount,"TRANSFER","TRANSFER",
                                "ACCOUNT TRANSFER",transaction_date,account_balance))
        transaction_id=self.db.cursor.lastrowid
        self.db.connection.commit()
        return Transaction(transaction_id=transaction_id,
                           account_id=account_id,
                           transfer_account_id=transfer_account,
                           category_id=None,
                           amount=amount,
                           transaction_type="TRANSFER",
                           payment_method="TRANSFER",
                           description="ACCOUNT TRANSFER",
                           transaction_datetime=transaction_date,
                           balance_after_transaction=account_balance)

    def total_income(self):
        self.db.cursor.execute("SELECT SUM(amount) AS total_income FROM transactions WHERE transaction_type=?",
                               ("INCOME",))
        row=self.db.cursor.fetchone()
        if row["total_income"]  is None:
            return 0
        return row["total_income"]
    
    def total_expense(self):
        self.db.cursor.execute("SELECT SUM(amount) AS total_expense FROM transactions WHERE transaction_type=?",
                               ("EXPENSE",))
        row=self.db.cursor.fetchone()
        if row["total_expense"] is None:
            return 0
        return row["total_expense"]
    
    def net_saving(self):
        income=self.total_income()
        expense=self.total_expense()
        return income-expense
    
    def total_balance(self):
        self.db.cursor.execute("SELECT SUM(current_balance) AS total_balance FROM accounts")
        row=self.db.cursor.fetchone()
        if row["total_balance"] is None:
            return 0
        return row["total_balance"]
    
    def dashboard(self):
        income=self.total_income()
        expense=self.total_expense()
        net_saving=self.net_saving()
        toal_balance=self.total_balance()
        print("dashboard")
        print(f"INCOME: {income}")
        print(f"EXPENSE: {expense}")
        print(f"SAVING: {net_saving}")
        print(f"TOTAL BALANCE: {toal_balance}")

    def category_wise_expense(self):
        self.db.cursor.execute("""SELECT c.category_name,SUM(t.amount) AS total 
                               FROM transactions t JOIN categories c 
                               ON t.category_id=c.category_id WHERE t.transaction_type= ?
                               GROUP BY c.category_name
""",("EXPENSE",))
        row=self.db.cursor.fetchall()
        if not row:
            return []
        return row
    def monthly_analysis(self,month):
        self.db.cursor.execute("""SELECT SUM(amount) AS income FROM transactions
                               WHERE transaction_type='INCOME' AND 
                               strftime('%Y-%m',transaction_datetime)=?""",
                               (month,))
        income_row=self.db.cursor.fetchone()
        income=(income_row["income"] if income_row["income"] else 0)

        self.db.cursor.execute("""SELECT SUM(amount) AS expense FROM transactions
                               WHERE transaction_type='EXPENSE' AND 
                               strftime('%Y-%m',transaction_datetime)=?""",
                               (month,))
        expense_row=self.db.cursor.fetchone()
        expense=(expense_row["expense"] if expense_row["expense"] else 0)

        return {"income": income,
                "expense": expense,
                "saving": income-expense}
    
    def income_month_trend(self):
        self.db.cursor.execute("""SELECT strftime('%Y-%m, transaction_datetime') AS month,
                               SUM(amount) AS income FROM transactions WHERE
                               transaction_type = 'INCOME' GROUP BY month ORDER BY month
""")
        return self.db.cursor.fetchall()
    
    def expense_month_trend(self):
        self.db.cursor.execute("""SELECT strftime('%Y-%m, transaction_datetime') AS month,
                               SUM(amount) AS expense FROM transactions WHERE
                               transaction_type = 'EXPENSE' GROUP BY month ORDER BY month
""")
        return self.db.cursor.fetchall()



        



            
        




    
