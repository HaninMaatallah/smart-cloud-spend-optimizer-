
def calculate_shutdown_savings(monthly_cost, approved=False):

    if not approved:
        return 0

    return round(float(monthly_cost), 2)


def calculate_rightsizing_savings(
    current_cost,
    proposed_cost
):

    if current_cost < 0 or proposed_cost < 0:
        raise ValueError("Costs cannot be negative.")

    if proposed_cost > current_cost:
        raise ValueError("Proposed cost cannot exceed current cost.")

    return round(current_cost - proposed_cost, 2)


def calculate_annual_savings(monthly_savings):

    return round(monthly_savings * 12, 2)


def calculate_savings_percentage(
    current_monthly_cost,
    monthly_savings
):

    if current_monthly_cost <= 0:
        return 0

    return round(
        monthly_savings / current_monthly_cost * 100,
        2
    )
