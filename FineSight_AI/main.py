from database.database_manager import DatabaseManager
from services.account_service import AccountService
from services.category_service import categoryService
from services.transaction_service import transactionService
from analytics.chart_service import chartService

db = DatabaseManager()
db.create_table()

account_service = AccountService(db)
category_service = categoryService(db)
transaction_service = transactionService(
    db,
    account_service,
    category_service
)
chart_service = chartService(transaction_service)


while True:

    print("\n" + "=" * 40)
    print("         FinSight AI")
    print("=" * 40)

    print("1. Add Account")
    print("2. View Accounts")

    print("\n--- Categories ---")
    print("3. Add Category")
    print("4. View Categories")

    print("\n--- Transactions ---")
    print("5. Add Transaction")
    print("6. View Transactions")
    print("7. Transfer Money")

    print("\n--- Reports ---")
    print("8. Dashboard")
    print("9. Category Wise Expense")
    print("10. Monthly Analysis")

    print("\n--- Charts ---")
    print("11. Expense Pie Chart")
    print("12. Income vs Expense")
    print("13. Income Trend")
    print("14. Expense Trend")

    print("\n0. Exit")

    choice = input("\nEnter Choice: ").strip()

    try:

        if choice == "1":

            account_name = input("Account Name: ")
            account_type = input("Account Type: ")
            balance = float(input("Opening Balance: "))

            from models.account import Account
            from datetime import datetime

            account = Account(
                None,
                account_name,
                account_type,
                balance,
                datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            )

            account_service.add_account(account)

            print("Account Added Successfully")

        elif choice == "2":

            accounts = account_service.view_account()

            if not accounts:
                print("No Accounts Found")
            else:
                for account in accounts:
                    account.display()

        elif choice == "3":

            from models.category import Category
            from datetime import datetime

            category_name = input("Category Name: ")

            category = Category(
                None,
                category_name,
                datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            )

            category_service.add_category(category)

            print("Category Added Successfully")

        elif choice == "4":

            categories = category_service.view_category()

            if not categories:
                print("No Categories Found")
            else:
                for category in categories:
                    category.display_category()

        elif choice == "5":

            transaction = transaction_service.add_transaction()

            if transaction:
                print("Transaction Added Successfully")

        elif choice == "6":

            transactions = transaction_service.view_transaction()

            if not transactions:
                print("No Transactions Found")
            else:
                for transaction in transactions:
                    transaction.display()

        elif choice == "7":

            transfer = transaction_service.transfer_money()

            if transfer:
                print("Transfer Successful")

        elif choice == "8":

            transaction_service.dashboard()

        elif choice == "9":

            expenses = transaction_service.category_wise_expense()

            if not expenses:
                print("No Expense Data")
            else:
                for expense in expenses:
                    print(
                        expense["category_name"],
                        expense["total"]
                    )

        elif choice == "10":

            month = input(
                "Enter Month (YYYY-MM): "
            )

            report = transaction_service.monthly_analysis(
                month
            )

            print(report)

        elif choice == "11":

            chart_service.expense_chart()

        elif choice == "12":

            chart_service.income_Expense()

        elif choice == "13":

            chart_service.income_trend()

        elif choice == "14":

            chart_service.expense_trend()

        elif choice == "0":

            db.databaseClose()

            print("Thank You For Using FinSight AI")
            break

        else:
            print("Invalid Choice")

    except Exception as e:
        print(f"Error: {e}")