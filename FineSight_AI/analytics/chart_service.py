import matplotlib.pyplot as plt

class chartService:
    def __init__(self,transaction_service):
        self.transaction_service=transaction_service
    
    def expense_chart(self):
        expense=self.transaction_service.category_wise_expense()
        if not expense:
            print("no expense present")
            return None
        labels = []
        amount = []
        for expenses in expense:
            labels.append(expenses["category_name"])
            amount.append(expenses["total"])
        plt.figure(figsize=(8,8))
        plt.pie(amount,labels=labels,autopct="1.1f%%")
        plt.title("expense_chart")
        plt.show()

    def income_Expense(self):
        income=self.transaction_service.total_income()
        expense=self.transaction_service.total_expense()
        labels=["Income","Expense"]
        value=[income,expense]
        plt.figure(figsize=(8,5))
        plt.bar(labels,value)
        plt.title("Income Vs Expense")
        plt.xlabel("Type")
        plt.ylabel("Amount")
        plt.show()    

    def income_trend(self):
        income=self.transaction_service.income_month_trend()
        if not income:
            print("no value")
            return None
        months=[]
        value=[]
        for incomes in income:
            months.append(incomes["month"])
            value.append(incomes["income"])
        plt.figure(figsize=(10,5))
        plt.plot(months,value,marker="o")
        plt.title("Income Month Trend")
        plt.xlabel("month")
        plt.ylabel("income")
        plt.grid(True)
        plt.show()

    def expense_trend(self):
        expense=self.transaction_service.expense_month_trend()
        if not expense:
            print("no value")
            return None
        months=[]
        value=[]
        for expenses in expense:
            months.append(expenses["month"])
            value.append(expenses["expense"])
        plt.figure(figsize=(10,5))
        plt.plot(months,value,marker="o")
        plt.title("Expense Trend")
        plt.xlabel("month")
        plt.ylabel("expense")
        plt.grid(True)
        plt.show()