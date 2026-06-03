import pandas as pd

df = pd.read_csv("data/credit_card_transactions.csv")
df['trans_date_trans_time'] = pd.to_datetime(df['trans_date_trans_time'])

# Pick one user
one_user = df['cc_num'].iloc[0]
user_df = df[df['cc_num'] == one_user].copy()

total = user_df['amt'].sum()
by_category = user_df.groupby('category')['amt'].sum().sort_values(ascending=False)

print("=" * 50)
print("SPENDING INSIGHTS REPORT")
print("=" * 50)

# Insight 1: Top spending categories with percentages
print("\n📊 WHERE YOUR MONEY GOES:")
for category, amount in by_category.head(5).items():
    percent = (amount / total) * 100
    print(f"  {category:20s} ${amount:>10,.2f}  ({percent:.1f}%)")

# Insight 2: Suggest limits (10% cut on top 3 categories)
print("\n💡 SUGGESTED MONTHLY LIMITS (to save 10%):")
months = user_df['trans_date_trans_time'].dt.to_period('M').nunique()
for category, amount in by_category.head(3).items():
    monthly_avg = amount / months
    suggested = monthly_avg * 0.9
    print(f"  {category:20s} currently ${monthly_avg:>8,.2f}/mo  →  limit ${suggested:>8,.2f}/mo")

# Insight 3: Potential savings
top3_total = by_category.head(3).sum()
potential_savings = top3_total * 0.1
print(f"\n💰 Cutting top 3 categories by 10% saves ${potential_savings:,.2f} over {months} months")