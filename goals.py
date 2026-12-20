
def calculate_goal(target, current_savings, monthly_saving):

    if target <= 0:
        raise ValueError("Target must be positive.")

    if current_savings < 0 or monthly_saving < 0:
        raise ValueError("Savings cannot be negative.")

    remaining = max(0, target - current_savings)

    if remaining == 0:
        months = 0
    elif monthly_saving == 0:
        months = None
    else:
        months = -(-remaining // monthly_saving)

    return {
        "target": target,
        "current_savings": current_savings,
        "remaining": remaining,
        "monthly_saving": monthly_saving,
        "months_required": months
    }
