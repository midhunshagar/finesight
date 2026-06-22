import sqlite3
from models.category import Category
class categoryService:
    def __init__(self,database_manager):
        self.db=database_manager

    def map_row_to_category(self,row):
        return Category(category_id=row["category_id"],
                        category_name=row["category_name"],
                        created_at=row["created_at"])

    def add_category(self,category):
        if not category.category_name.strip():
            raise ValueError("enter valid name")
        try:
            self.db.cursor.execute("INSERT INTO categories(category_name,created_at) VALUES(?,?)",
                               (category.category_name,category.created_at))
            self.db.connection.commit()
            print("category saved")
        except sqlite3.IntegrityError:
            raise ValueError("category already exist")

    def view_category(self):
        self.db.cursor.execute("SELECT * FROM categories")
        rows=self.db.cursor.fetchall()
        categories=[]
        print("====Category Details====")
        for row in rows:
            category=self.map_row_to_category(row)
            categories.append(category)
        return categories

    def view_category_by_id(self,category_id):
        self.db.cursor.execute("SELECT * FROM categories WHERE category_id = ?",
        (category_id,))
        row=self.db.cursor.fetchone()
        if row is not None:
            return self.map_row_to_category(row)
        else:
            return None

    def delete_category(self,category_id):
        category=self.view_category_by_id(category_id)
        if category is not None:
            self.db.cursor.execute("DELETE FROM categories WHERE category_id=?",
                                   (category_id,))
            self.db.connection.commit()
            return True
        else:
            return False

    def update_category(self,category_id,category_name=None):
        category=self.view_category_by_id(category_id)
        if not category:
            return False
        
        if category_name is not None:
            if not category_name.strip():
                raise ValueError("enter valid name")
            category.category_name=category_name
        try:
            self.db.cursor.execute("UPDATE categories SET category_name = ? WHERE category_id=?",
                                   (category.category_name,category.category_id))
            self.db.connection.commit()
            return category
        except sqlite3.IntegrityError:
            raise ValueError("category already exists")
    
    def count_category(self):
        self.db.cursor.execute("SELECT COUNT(*) AS total FROM categories")
        row=self.db.cursor.fetchone()
        return row["total"]

                    
