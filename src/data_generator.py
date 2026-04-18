import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def generate_synthetic_data(records=100):
    categories = ['Food', 'Transport', 'Bills', 'Rent', 'Shopping', 'Entertainment', 'Salary']
    types = ['Expense', 'Expense', 'Expense', 'Expense', 'Expense', 'Expense', 'Income']
    
    data = []
    start_date = datetime(2024, 1, 1)

    for i in range(records):
        date = start_date + timedelta(days=np.random.randint(0, 90))
        cat_idx = np.random.randint(0, len(categories))
        category = categories[cat_idx]
        trans_type = types[cat_idx]
        
        # Salary is high, others are lower
        amount = np.random.randint(20000, 50000) if category == 'Salary' else np.random.randint(100, 5000)
        
        data.append([date.strftime('%Y-%m-%d'), category, f"Transaction {i}", amount, trans_type])

    df = pd.DataFrame(data, columns=['Date', 'Category', 'Description', 'Amount', 'Type'])
    df.to_csv('data/expenses.csv', index=False)
    print("✅ Synthetic dataset created in data/expenses.csv")

if __name__ == "__main__":
    import os
    if not os.path.exists('data'): os.makedirs('data')
    generate_synthetic_data()