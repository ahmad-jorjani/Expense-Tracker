from datetime import datetime


class Expense:
    def __init__(self, amount, description, category, date_time=None, id=None):
        self.id = id
        self.amount = amount
        self.description = description
        self.category = category
        self.date_time = date_time

        if self.date_time is None:
            now = datetime.now()
            self.date_time = now.strftime("%Y-%m-%d %H:%M")

    def __repr__(self):
        return f"Expense(id={self.id}, amount={self.amount}, description='{self.description}', category='{self.category}', date_time='{self.date_time}')"

    def __str__(self):
        description = (
            self.description[:22] + "..."
            if len(self.description) > 25
            else self.description
        )

        return f"#{self.id:<2} | {description:<25} | {self.category:<13} | {self.amount:>8.2f}$"
