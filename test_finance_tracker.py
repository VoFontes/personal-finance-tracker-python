from finance_tracker import calculate_total_income, calculate_total_expenses


def test_calculate_total_income():
    transactions = [
        {
            "date": "2026-08-07",
            "type": "income",
            "category": "Salary",
            "description": "Paycheck",
            "amount": "2000"
        },
        {
            "date": "2026-08-07",
            "type": "expense",
            "category": "Food",
            "description": "Groceries",
            "amount": "150"
        }
    ]

    assert calculate_total_income(transactions) == 2000


def test_calculate_total_expenses():
    transactions = [
        {
            "date": "2026-08-07",
            "type": "income",
            "category": "Salary",
            "description": "Paycheck",
            "amount": "2000"
        },
        {
            "date": "2026-08-07",
            "type": "expense",
            "category": "Food",
            "description": "Groceries",
            "amount": "150"
        },
        {
            "date": "2026-08-07",
            "type": "expense",
            "category": "Transportation",
            "description": "Gas",
            "amount": "60"
        }
    ]

    assert calculate_total_expenses(transactions) == 210