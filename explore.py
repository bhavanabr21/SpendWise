import pandas as pd

# Load the dataset
df = pd.read_csv("data/credit_card_transactions.csv")

# Basic look
print("Shape:", df.shape)
print("\nColumns:", df.columns.tolist())
print("\nFirst few rows:")
print(df.head())

# What categories exist?
print("\nSpending categories:")
print(df['category'].value_counts())

# Total spending
print("\nTotal amount spent:", df['amt'].sum())