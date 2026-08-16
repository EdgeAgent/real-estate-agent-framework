import matplotlib.pyplot as plt
import numpy as np

years = np.arange(1, 11)
# Cumulative Rent Expense (assuming 5% annual increase)
rent_base = 60000
rent_expense = []
total_rent = 0
for y in years:
    total_rent += rent_base * ((1.05) ** (y - 1))
    rent_expense.append(total_rent)

# Mortgage Equity Accumulation + Appreciation
equity_accumulation = [15000 * y + (50000 * (1.04**y)) for y in years]

plt.style.use('seaborn-v0_8-darkgrid' if 'seaborn-v0_8-darkgrid' in plt.style.available else 'default')
fig, ax = plt.subplots(figsize=(10, 6), dpi=300)

ax.plot(years, rent_expense, label='Cumulative Rent Expense (Sunk Cost)', color='#ef4444', linewidth=3, marker='o')
ax.plot(years, equity_accumulation, label='Property Equity & Net Asset Value', color='#10b981', linewidth=3, marker='s')

ax.set_title('10-Year Financial Impact: Renting vs. Autonomous Property Ownership', fontsize=14, fontweight='bold', pad=15)
ax.set_xlabel('Timeline (Years)', fontsize=12, fontweight='bold')
ax.set_ylabel('Cumulative Value (USD)', fontsize=12, fontweight='bold')
ax.yaxis.set_major_formatter('${x:,.0f}')
ax.legend(frameon=True, fontsize=11)

plt.tight_layout()
plt.savefig('/home/ubuntu/re-aaf-edit/assets/equity_vs_rent.png')
plt.close()
print("Equity chart generated.")
