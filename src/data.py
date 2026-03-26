import numpy as np
import pandas as pd


def generate_loan_portfolio(n_loans=100, seed=42):
    rng = np.random.default_rng(seed)

    risk_types = rng.choice(
        ["low", "medium", "high"],
        size=n_loans,
        p=[0.4, 0.4, 0.2]
    )

    loan_amounts = []
    pd_values = []
    lgd_values = []

    for risk in risk_types:
        if risk == "low":
            loan_amounts.append(rng.uniform(50_000, 150_000))
            pd_values.append(rng.uniform(0.01, 0.03))
            lgd_values.append(rng.uniform(0.35, 0.50))
        elif risk == "medium":
            loan_amounts.append(rng.uniform(100_000, 250_000))
            pd_values.append(rng.uniform(0.03, 0.07))
            lgd_values.append(rng.uniform(0.45, 0.60))
        else:
            loan_amounts.append(rng.uniform(150_000, 400_000))
            pd_values.append(rng.uniform(0.07, 0.15))
            lgd_values.append(rng.uniform(0.55, 0.75))

    portfolio = pd.DataFrame({
        "loan_id": range(1, n_loans + 1),
        "risk_type": risk_types,
        "loan_amount": loan_amounts,
        "pd": pd_values,
        "lgd": lgd_values
    })

    return portfolio
