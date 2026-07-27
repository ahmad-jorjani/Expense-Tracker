# Mistakes & Lessons Learned

This file contains the mistakes I made while building this project and what I learned from them.

---

## 1. SQL UPDATE syntax

❌ Wrong

```sql
UPDATE expenses
SET amount, description, category
WHERE id = ?
VALUES (?, ?, ?)
```

✅ Correct

```sql
UPDATE expenses
SET amount = ?, description = ?, category = ?
WHERE id = ?
```

**Lesson**

- UPDATE doesn't use VALUES.
- Each column must be assigned with `=`.

---

## 2. DELETE typo

I accidentally wrote:

```sql
DELTE FROM expenses
```

instead of

```sql
DELETE FROM expenses
```

---

## 3. One-element tuple

I forgot that

```python
(id)
```

is **not** a tuple.

Correct:

```python
(id,)
```

---

## 4. fetchone() can return None

I got this error:

```python
TypeError: 'NoneType' object is not subscriptable
```

because no expense existed.

Wrong:

```python
return self._convert_row_to_expense_object(row)
```

Correct:

```python
if row is None:
    return None
```

---

## 5. fetchone() vs fetchall()

- `fetchone()` returns one row or `None`.
- `fetchall()` always returns a list.

Even if there are no rows:

```python
[]
```

not

```python
None
```

---

## 6. SUM() returns None

When the table is empty:

```sql
SELECT SUM(amount)
```

returns

```python
(None,)
```

instead of

```python
(0,)
```

Solution:

```python
if row[0] is None:
    return 0
```

---

## 7. Float precision

```python
25.240000000000002
```

This is a floating-point precision issue.

For displaying money:

```python
f"{amount:.2f}"
```

---

## 8. Validation should return cleaned values

Wrong:

```python
validate_amount(amount)
```

Correct:

```python
amount = validate_amount(amount)
```

Otherwise changes (like converting `"25"` to `25.0`) are lost.

---

## 9. Don't raise strings

Wrong:

```python
raise "Error"
```

Correct:

```python
raise ValueError("Error")
```

---

## 10. try/except doesn't always need else

Use `else` only when code should run **only if** no exception happened.

Otherwise writing code after `try/except` is usually simpler.

---

## 11. SQLite REAL is float

SQLite stores REAL values as floating-point numbers.

Trailing zeros are not preserved.

```
3.50 -> 3.5
55.00 -> 55.0
```

Display formatting solves this:

```python
f"{amount:.2f}"
```

---

## 12. Objects should create their own timestamp

Instead of generating time inside the database layer, the `Expense` object creates its own timestamp when none is provided.

This keeps responsibilities separated.

---

## 13. Separation of responsibilities

- `main.py` → User Interface
- `tracker.py` → Business Logic
- `database.py` → SQLite
- `validators.py` → Input Validation
- `expense.py` → Expense Model

Keeping each file responsible for one thing makes the project easier to maintain.

---

## 14. Learned Python features

- f-strings
- format specifiers (`:.2f`, `<`, `>`, `^`)
- `setattr()`
- `sqlite3.Row`
- list comprehension
- helper methods
- private methods (`_method`)
- exceptions
- `datetime.strptime()`
- `datetime.strftime()`