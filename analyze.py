import pandas as pd

# Load data
df = pd.read_csv("data/credit_card_transactions.csv")

# Convert the date column to real dates
df['trans_date_trans_time'] = pd.to_datetime(df['trans_date_trans_time'])

# Pick ONE user to analyze (by their card number)
one_user = df['cc_num'].iloc[0]   # grabs the first user's card
user_df = df[df['cc_num'] == one_user].copy()

print(f"Analyzing user with card: {one_user}")
print(f"Total transactions: {len(user_df)}")
print(f"Total spent: ${user_df['amt'].sum():.2f}")

# Add a 'month' column
user_df['month'] = user_df['trans_date_trans_time'].dt.to_period('M')

# Spending by category
print("\n--- Spending by Category ---")
by_category = user_df.groupby('category')['amt'].sum().sort_values(ascending=False)
print(by_category)

# Spending by month
print("\n--- Spending by Month ---")
by_month = user_df.groupby('month')['amt'].sum()
print(by_month)