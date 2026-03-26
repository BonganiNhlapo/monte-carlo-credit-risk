import numpy as np


def run_monte_carlo(portfolio, n_simulations=10000, seed=42):
    rng = np.random.default_rng(seed)

    loan_amounts = portfolio["loan_amount"].values
    pd_values = portfolio["pd"].values
    lgd_values = portfolio["lgd"].values

    losses = np.zeros(n_simulations)

    for i in range(n_simulations):
        random_draws = rng.random(len(portfolio))
        defaults = random_draws < pd_values
        loss = np.sum(loan_amounts * lgd_values * defaults)
        losses[i] = loss

    return losses
