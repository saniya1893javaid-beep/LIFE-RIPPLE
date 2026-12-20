
def analyze_risk(income, expenses, inflation_rate):

    if income <= 0 or expenses < 0:
        raise ValueError("Invalid financial values.")

    if not 0 <= inflation_rate <= 100:
        raise ValueError("Invalid inflation rate.")

    increased_expenses = expenses * (
        1 + inflation_rate / 100
    )

    new_savings = income - increased_expenses

    if new_savings < 0:
        status = "High pressure"
    elif new_savings < income * 0.1:
        status = "Moderate pressure"
    else:
        status = "Manageable"

    return {
        "projected_expenses": round(increased_expenses, 2),
        "projected_savings": round(new_savings, 2),
        "risk_status": status
    }
