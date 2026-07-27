from database import DatabaseManager
from expense import Expense
from validators import (
    validate_expense,
    validate_category,
    validate_category_and_date,
    validate_expense_id,
)


class ExpenseTracker:
    def __init__(self):
        self.db = DatabaseManager()

    def close(self):
        self.db.close()

    def add_expense(self, amount, description, category):
        amount, description, category = validate_expense(amount, description, category)

        expense_obj = Expense(amount=amount, description=description, category=category)
        return self.db.insert_expense(expense_obj)

    def find_expense_by_id(self, expense_id):
        expense_id = validate_expense_id(expense_id)

        return self.db.get_expense_by_id(expense_id)

    def delete_expense(self, expense_id):
        expense_id = validate_expense_id(expense_id)

        return self.db.delete_expense(expense_id)

    def update_expense(self, expense_obj):
        expense_obj.amount, expense_obj.description, expense_obj.category = (
            validate_expense(
                expense_obj.amount, expense_obj.description, expense_obj.category
            )
        )

        return self.db.update_expense(expense_obj)

    def search_by_category(self, category):
        category = validate_category(category)

        return self.db.search_by_category(category)

    def show_all_expenses(self):
        return self.db.get_all_expenses()

    def highest_expense(self):
        return self.db.get_highest_expense()

    def total_expenses(self):
        return self.db.get_total_expenses()

    def total_expenses_by_category(self, category):
        category = validate_category(category)

        return self.db.get_total_expenses_by_category(category)

    def total_expense_by_category_and_date(self, category, date):
        category, date = validate_category_and_date(category, date)

        return self.db.get_total_expenses_by_category_and_date(category, date)
