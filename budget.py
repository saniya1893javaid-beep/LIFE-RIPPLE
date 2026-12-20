
def calculate_budget(income, expenses):

    if income <= 0:
        raise ValueError("Income must be greater than zero.")

    if expenses < 0:
        raise ValueError("Expenses cannot be negative.")

    savings = income - expenses

    savings_percentage = (savings / income) * 100

    return {
        "income": income,
        "expenses": expenses,
        "savings": savings,
        "savings_percentage": round(savings_percentage, 2),
        "financial_status": "Surplus" if savings >= 0 else "Deficit"
    }
