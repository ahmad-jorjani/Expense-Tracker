import sqlite3
from expense import Expense


class DatabaseManager:
    def __init__(self, database_name="expense.db"):
        self.conn = sqlite3.connect(database_name)
        self.conn.row_factory = sqlite3.Row
        self.cursor = self.conn.cursor()
        self.create_table()

    def _convert_row_to_expense_object(self, row):
        return Expense(
            id=row["id"],
            amount=row["amount"],
            description=row["description"],
            category=row["category"],
            date_time=row["date_time"],
        )

    def _convert_rows_to_expense_objects(self, rows):
        return [self._convert_row_to_expense_object(row) for row in rows]

    def _get_total(self, query, parameters=None):
        if parameters is None:
            self.cursor.execute(query)
        else:
            self.cursor.execute(query, parameters)
        row = self.cursor.fetchone()

        if row[0] is None:
            return 0

        return f"{row[0]:.2f}"

    def close(self):
        self.conn.close()

    def create_table(self):
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            amount REAL NOT NULL,
            description TEXT,
            category TEXT NOT NULL,
            date_time TEXT NOT NULL
            )
            """)
        self.conn.commit()

    def insert_expense(self, expense_obj):
        self.cursor.execute(
            """
            INSERT INTO expenses (
                amount,
                description,
                category,
                date_time
            )
            VALUES (?, ?, ?, ?)
            
            """,
            (
                expense_obj.amount,
                expense_obj.description,
                expense_obj.category,
                expense_obj.date_time,
            ),
        )

        self.conn.commit()
        return self.cursor.rowcount > 0

    def get_expense_by_id(self, expense_id):
        self.cursor.execute(
            """
        SELECT * FROM expenses WHERE id = ?
        """,
            (expense_id,),
        )
        row = self.cursor.fetchone()
        if row is None:
            return None
        return self._convert_row_to_expense_object(row)

    def get_all_expenses(self):
        self.cursor.execute("""
            SELECT * FROM expenses
                
            """)
        rows = self.cursor.fetchall()
        return self._convert_rows_to_expense_objects(rows)

    def search_by_category(self, category):
        self.cursor.execute(
            """
            SELECT * FROM expenses WHERE category = ?
            """,
            (category,),
        )
        rows = self.cursor.fetchall()
        return self._convert_rows_to_expense_objects(rows)

    def delete_expense(self, expense_id):
        self.cursor.execute(
            """
        DELETE FROM expenses WHERE id = ?
        """,
            (expense_id,),
        )
        self.conn.commit()

        return self.cursor.rowcount > 0

    def update_expense(self, expense_obj):
        self.cursor.execute(
            """
        UPDATE expenses 
        SET  amount = ?, description = ?, category = ?, date_time = ?
        WHERE id = ?
        """,
            (
                expense_obj.amount,
                expense_obj.description,
                expense_obj.category,
                expense_obj.date_time,
                expense_obj.id,
            ),
        )
        self.conn.commit()

        return self.cursor.rowcount > 0

    def get_highest_expense(self):
        self.cursor.execute("""
            SELECT * FROM expenses
            ORDER BY amount DESC
            LIMIT 1
            """)
        row = self.cursor.fetchone()
        if row is None:
            return None

        return self._convert_row_to_expense_object(row)

    def get_total_expenses(self):
        query = """
            SELECT SUM(amount)
            FROM expenses
            """
        return self._get_total(query)

    def get_total_expenses_by_category(self, category):
        query = """
            SELECT SUM(amount)
            FROM expenses WHERE category = ?
            """
        return self._get_total(query, parameters=(category,))

    def get_total_expenses_by_category_and_date(self, category, date_time):
        query = """
            SELECT SUM(amount)
            FROM expenses WHERE category = ? AND DATE(date_time) = ?
            """
        return self._get_total(query, parameters=(category, date_time))
