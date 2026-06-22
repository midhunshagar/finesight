import sqlite3
class DatabaseManager:

    def __init__(self):
        self.connection = sqlite3.connect("finsight.db")
        self.connection.row_factory = sqlite3.Row
        self.cursor = self.connection.cursor()
        print("database created")
    
    def create_table(self):
        self.cursor.execute("CREATE TABLE IF NOT EXISTS accounts(account_id INTEGER PRIMARY KEY AUTOINCREMENT,account_name TEXT NOT NULL,account_type TEXT NOT NULL,current_balance REAL NOT NULL,created_at TEXT NOT NULL)")
        self.cursor.execute("CREATE TABLE IF NOT EXISTS categories(category_id INTEGER PRIMARY KEY AUTOINCREMENT,category_name TEXT NOT NULL UNIQUE,created_at TEXT NOT NULL)")
        self.cursor.execute("CREATE TABLE IF NOT EXISTS transactions(transaction_id INTEGER PRIMARY KEY AUTOINCREMENT,account_id INTEGER NOT NULL,transfer_account_id INTEGER,category_id INTEGER,amount REAL NOT NULL,transaction_type TEXT NOT NULL,payment_method TEXT NOT NULL,description TEXT,transaction_datetime TEXT NOT NULL,balance_after_transaction REAL NOT NULL,FOREIGN KEY(account_id) REFERENCES accounts(account_id),FOREIGN KEY(transfer_account_id) REFERENCES accounts(account_id),FOREIGN KEY(category_id) REFERENCES categories(category_id))")
        self.connection.commit()
        print("table created")
        print("category created")
        print("transaction created")
    def databaseClose(self):
        self.connection.close()