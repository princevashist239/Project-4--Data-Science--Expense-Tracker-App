import pandas as pd

def clean_data(input_file, output_file):
    df = pd.read_csv(input_file)
    
    # Remove duplicates and nulls [cite: 375, 380]
    df = df.drop_duplicates().dropna(subset=['Date', 'Amount', 'Category'])
    
    # Standardization [cite: 382, 385]
    df['Date'] = pd.to_datetime(df['Date'])
    df['Category'] = df['Category'].str.strip().str.title()
    df['Type'] = df['Type'].str.strip().str.title()
    
    # Feature Engineering [cite: 388, 390]
    df['Month'] = df['Date'].dt.month_name()
    df['Weekday'] = df['Date'].dt.day_name()
    df['Month_Num'] = df['Date'].dt.month
    
    df.to_csv(output_file, index=False)
    print(f"✅ Cleaned data saved to {output_file}")

if __name__ == "__main__":
    clean_data('data/expenses.csv', 'data/cleaned_expenses.csv')