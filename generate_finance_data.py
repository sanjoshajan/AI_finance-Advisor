import pandas as pd
import numpy as np

# Generate 100 realistic financial records
np.random.seed(42)
data = []

for _ in range(100):
    income = np.random.randint(20000, 100000)
    rent = np.random.randint(0.1 * income, 0.3 * income)
    food = np.random.randint(0.05 * income, 0.15 * income)
    shopping = np.random.randint(0.05 * income, 0.2 * income)
    entertainment = np.random.randint(0.02 * income, 0.1 * income)
    bills = np.random.randint(0.03 * income, 0.1 * income)
    investments = np.random.randint(0.05 * income, 0.2 * income)

    total_expenses = rent + food + shopping + entertainment + bills + investments
    savings = max(income - total_expenses, 0)  # never negative

    data.append([income, rent, food, shopping, entertainment, bills, investments, savings])

df = pd.DataFrame(data, columns=['Income', 'Rent', 'Food', 'Shopping', 'Entertainment', 'Bills', 'Investments', 'Savings'])
df.to_csv('finance_data.csv', index=False)

print("✅ Realistic finance_data.csv generated!")
