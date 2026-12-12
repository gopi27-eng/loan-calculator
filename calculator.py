from typing import Literal, Dict, Any


def calculate_loan(
    loan_amount: float,
    annual_interest: float,
    years: float,
    mode: Literal["emi", "simple"] = "emi",
) -> Dict[str, Any]:
    """
    Calculate loan breakdown: monthly payment, total interest, and total payable amount.

    Args:
        loan_amount: Principal loan amount (> 0).
        annual_interest: Annual interest rate in percentage (>= 0).
        years: Loan tenure in years (> 0).
        mode: 'emi' for reducing balance monthly compounding, 'simple' for flat simple interest.

    Returns:
        Dictionary containing principal, total_interest, total_amount, and monthly_emi.
    """
    if loan_amount <= 0:
        raise ValueError("Loan amount must be greater than 0.")
    if annual_interest < 0:
        raise ValueError("Annual interest rate cannot be negative.")
    if years <= 0:
        raise ValueError("Number of years must be greater than 0.")

    total_months = round(years * 12)
    if total_months < 1:
        total_months = 1

    if mode == "simple":
        total_interest = loan_amount * (annual_interest / 100.0) * years
        total_amount = loan_amount + total_interest
        monthly_emi = total_amount / total_months
    elif mode == "emi":
        monthly_rate = (annual_interest / 100.0) / 12.0
        if monthly_rate == 0:
            monthly_emi = loan_amount / total_months
        else:
            factor = (1 + monthly_rate) ** total_months
            monthly_emi = (loan_amount * monthly_rate * factor) / (factor - 1)
        total_amount = monthly_emi * total_months
        total_interest = total_amount - loan_amount
    else:
        raise ValueError("Invalid mode. Choose 'emi' or 'simple'.")

    return {
        "mode": mode,
        "loan_amount": round(loan_amount, 2),
        "annual_interest": round(annual_interest, 2),
        "years": years,
        "total_months": total_months,
        "monthly_emi": round(monthly_emi, 2),
        "total_interest": round(total_interest, 2),
        "total_amount": round(total_amount, 2),
    }
