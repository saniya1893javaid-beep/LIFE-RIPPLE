
def validate_finances(income, expenses):

    if income <= 0:
        raise ValueError("Income must be greater than zero.")

    if expenses < 0:
        raise ValueError("Expenses cannot be negative.")

    if expenses > income:
        return {
            "valid": True,
            "warning": "Your expenses exceed your income."
        }

    return {
        "valid": True,
        "warning": None
    }
