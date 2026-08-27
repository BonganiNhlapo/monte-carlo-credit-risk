# Monte Carlo Credit Risk Simulation

A small Python project exploring how Monte Carlo simulation can be used to model credit risk in a loan portfolio.

I built this project as a self-directed learning exercise to understand how probability, simulation, and basic risk measures can be applied to a financial problem.

## Project Overview

In credit risk, a bank does not know in advance which borrowers will default or how much money will ultimately be lost.

This project creates a **synthetic loan portfolio** and simulates many possible default scenarios.

For each simulation:

1. Borrower defaults are randomly generated using their Probability of Default (PD).
2. Losses are calculated using Exposure at Default (EAD) and Loss Given Default (LGD).
3. The losses from all loans are summed to obtain the total portfolio loss.
4. The process is repeated thousands of times to create a distribution of possible portfolio losses.

The resulting distribution is then used to calculate:

- Expected Loss (EL)
- Value at Risk (VaR)
- Expected Shortfall (ES)

## Example Results

One simulation run produced:

| Risk Measure | Result |
|---|---:|
| Expected Loss | R1,114,926.11 |
| 95% VaR | R1,782,601.36 |
| 95% Expected Shortfall | R1,974,683.30 |

These results are based on a **synthetic portfolio and simplified assumptions** and should not be interpreted as real-world bank risk estimates.

## Method

For a loan \(i\), the simulated loss is approximately:

\[
L_i = D_i \times EAD_i \times LGD_i
\]

where:

- \(D_i\) = simulated default indicator
- \(EAD_i\) = Exposure at Default
- \(LGD_i\) = Loss Given Default

The total portfolio loss is:

\[
L = \sum_{i=1}^{N} L_i
\]

The simulation is repeated many times to approximate the portfolio loss distribution.

## Tools Used

- Python
- Jupyter Notebook
- NumPy
- Pandas
- Matplotlib

## Project Structure

```text
monte-carlo-credit-risk/
│
├── figures/        # Generated plots
├── results/        # Simulation results
├── notebooks/      # Jupyter notebooks
├── src/            # Python code
├── README.md
├── requirements.txt
└── .gitignore
