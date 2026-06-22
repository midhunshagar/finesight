class Category:
    def __init__(self,category_id,category_name,created_at):
        self.category_id=category_id
        self.category_name=category_name
        self.created_at=created_at
    def display(self):
        print("Category Details:")
        print(f"Category Id: {self.category_id}")
        print(f"Category Name: {self.category_name}")
        print(f"Created At: {self.created_at}")