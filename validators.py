from datetime import datetime

VALID_CATEGORIES = {
    "Food",
    "Drink",
    "Education",
    "Transport",
    "Entertainment",
    "Health",
    "Shopping",
    "Other",
}


def validate_amount(amount):
    try:
        amount = float(amount)

    except (TypeError, ValueError):
        raise ValueError("Amount must be a number")

    if amount <= 0:
        raise ValueError("Amount must be a postive number")

    return amount


def validate_description(description):
    if not isinstance(description, str):
        raise TypeError("Description must be a string")

    description = description.strip()
    if not description:
        raise ValueError("Description can not be empty")

    if len(description) > 100:
        raise ValueError("Description can't be longer than 100 charachters!")

    return description


def validate_category(category):
    if not isinstance(category, str):
        raise TypeError("Category must be a string")

    category = category.strip()
    if not category:
        raise ValueError("Category can not be empty")

    category = category.capitalize()
    if category not in VALID_CATEGORIES:
        raise ValueError(
            f"Invalid category. choose one of: {', '.join(VALID_CATEGORIES)}"
        )

    return category


def validate_date(date):
    if not isinstance(date, str):
        raise TypeError("Date must be a string")

    date = date.strip()
    if not date:
        raise ValueError("Date can not be empty")

    try:
        datetime.strptime(date, "%Y-%m-%d")

    except ValueError:
        raise ValueError("date musbe be in YYYY-MM-DD format")

    return date


def validate_expense(amount, description, category):
    amount = validate_amount(amount)
    description = validate_description(description)
    category = validate_category(category)

    return amount, description, category


def validate_category_and_date(category, date):
    category = validate_category(category)
    date = validate_date(date)

    return category, date


def validate_choice(choice, MIN, MAX):
    try:
        choice = int(choice)

    except (TypeError, ValueError):
        raise ValueError("Choice must be a number.")

    else:
        if not MIN <= choice <= MAX:
            raise ValueError(f"choice must be {MIN} to {MAX}")

    return choice


def validate_expense_id(expense_id):
    try:
        expense_id = int(expense_id)

    except (TypeError, ValueError):
        raise ValueError("Expense ID must be integer!")

    return expense_id
