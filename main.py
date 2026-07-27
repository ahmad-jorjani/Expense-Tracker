from tracker import ExpenseTracker
from validators import validate_choice

UPDATE_FIELDS = {1: "amount", 2: "description", 3: "category"}

tracker = ExpenseTracker()

while True:
    print("""
        =========== Expense Tracker ===========
        1. Add expense
        2. Show expenses
        3. Search by category
        4. Highest expense
        5. Total expenses
        6. Total expenses by category
        7. Total expenses by category and date
        8. Delte expense
        9. Update expense
        10. Exit
        """)

    while True:
        try:
            choice = input("enter your choice: ")
            choice = validate_choice(choice, MIN=1, MAX=10)
            break

        except ValueError as e:
            print(e)

    if choice == 1:
        amount = input("enter your cost: ")
        description = input("enter a description: ")
        category = input("enter a category: ")

        try:
            tracker.add_expense(amount, description, category)
            print("Expense Successfully created.")

        except (ValueError, TypeError) as e:
            print(e)

    elif choice == 2:
        expenses = tracker.show_all_expenses()

        if not expenses:
            print("No Expenses found!")

        else:
            for expense in expenses:
                print(expense)

    elif choice == 3:
        category = input("enter category you want to search: ")
        try:
            expenses = tracker.search_by_category(category)

            for exp in expenses:
                print(exp)

        except ValueError as e:
            print(e)

    elif choice == 4:
        expense = tracker.highest_expense()
        if expense is not None:
            print(expense)

        else:
            print("we don't have any expenses right now! go and add your expenses")

    elif choice == 5:
        total_expenses = tracker.total_expenses()
        print(f"Your total Expenses: {total_expenses}$")

    elif choice == 6:
        category = input("enter your category: ")
        try:
            result = tracker.total_expenses_by_category(category)
            print(f"Your total Expenses in {category} category was {result}$")

        except ValueError as e:
            print(e)

    elif choice == 7:
        category = input("enter a category: ")
        date = input("enter a date: ")

        try:
            result = tracker.total_expense_by_category_and_date(category, date)
            print(
                f"Your total Expenses in {category} category and {date} date was {result}$"
            )

        except ValueError as e:
            print(e)

    elif choice == 8:
        exp_id = input("enter expense id: ")

        try:
            delete = tracker.delete_expense(exp_id)

        except ValueError as e:
            print(e)

        else:
            print("Successfully delted!")

        if not delete:
            print("Id not found!")

    elif choice == 9:
        exp_id = input("enter expense id you want to change: ")

        try:
            expense = tracker.find_expense_by_id(exp_id)

        except ValueError as e:
            print(e)
            continue

        if not expense:
            print("expense not found!")

        else:
            print(expense)
            print("""
        which one do you want to change:
        1. amount
        2. description
        3. category
        4. cancel
                """)
            while True:
                try:
                    choice_update = input("Enter your choice(1-4): ")
                    choice_update = validate_choice(choice_update, MIN=1, MAX=4)
                    break

                except ValueError as e:
                    print(e)

            if choice_update == 4:
                continue

            field = UPDATE_FIELDS[choice_update]
            value = input("enter a new value: ")

            setattr(expense, field, value)

            try:
                tracker.update_expense(expense)

            except ValueError as e:
                print(e)

            else:
                print("successfully updated!")

    elif choice == 10:
        print("Goodbye!")
        tracker.close()
        break
