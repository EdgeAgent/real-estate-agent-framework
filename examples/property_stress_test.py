#!/usr/bin/env python3
"""
RE-AAF: Economic Stress Tester Agent (Simulation Module)
Simulates property performance under varying economic conditions.
"""

def simulate_noi(base_rent, vacancy_rate, operating_expenses):
    """
    Calculates Net Operating Income (NOI).
    """
    gross_income = base_rent * (1 - vacancy_rate)
    return gross_income - operating_expenses

def run_stress_test(base_rent, base_vacancy, base_expenses, interest_rate):
    """
    Simulates three economic scenarios: Baseline, High Vacancy, and High Interest.
    """
    scenarios = {
        "Baseline": {"vacancy": base_vacancy, "interest": interest_rate},
        "Downturn (High Vacancy)": {"vacancy": base_vacancy + 0.15, "interest": interest_rate},
        "Inflation (High Interest)": {"vacancy": base_vacancy, "interest": interest_rate + 0.03}
    }
    
    print(f"{'Scenario':<30} | {'NOI':<15} | {'Risk Status'}")
    print("-" * 60)
    
    for name, params in scenarios.items():
        noi = simulate_noi(base_rent, params["vacancy"], base_expenses)
        risk = "HIGH" if noi < (base_rent * 0.5) else "STABLE"
        print(f"{name:<30} | ${noi:,.2f} | {risk}")

if __name__ == "__main__":
    # Sample Property: $500,000 Base Rent, 5% Vacancy, $150,000 Expenses
    run_stress_test(500000, 0.05, 150000, 0.06)
