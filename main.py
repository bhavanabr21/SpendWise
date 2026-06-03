from fastapi import FastAPI
from fastapi.responses import HTMLResponse
import pandas as pd
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

app = FastAPI(title="SpendWise API")

# Serve the dashboard
@app.get("/dashboard", response_class=HTMLResponse)
def dashboard():
    with open("dashboard.html", "r", encoding="utf-8") as f:
        return f.read()

# Load data once when the app starts
df = pd.read_csv("data/credit_card_transactions.csv")
df['trans_date_trans_time'] = pd.to_datetime(df['trans_date_trans_time'])

# Set up the LLM
llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0.3,
    api_key=os.getenv("GROQ_API_KEY")
)

def get_breakdown(card_number):
    user_df = df[df['cc_num'] == card_number].copy()
    if len(user_df) == 0:
        return None, None, None
    total = user_df['amt'].sum()
    by_category = user_df.groupby('category')['amt'].sum().sort_values(ascending=False)
    return user_df, total, by_category

@app.get("/")
def home():
    return {"message": "SpendWise API is running!"}

@app.get("/spending/{card_number}")
def get_spending(card_number: int):
    user_df, total, by_category = get_breakdown(card_number)
    if user_df is None:
        return {"error": "No transactions found for this card"}

    breakdown = []
    for category, amount in by_category.items():
        breakdown.append({
            "category": category,
            "amount": round(amount, 2),
            "percent": round((amount / total) * 100, 1)
        })

    return {
        "card_number": card_number,
        "total_spent": round(total, 2),
        "transaction_count": len(user_df),
        "breakdown": breakdown
    }

@app.get("/insights/{card_number}")
def get_ai_insights(card_number: int, detailed: bool = False):
    user_df, total, by_category = get_breakdown(card_number)
    if user_df is None:
        return {"error": "No transactions found for this card"}

    months = user_df['trans_date_trans_time'].dt.to_period('M').nunique()

    if detailed:
        summary = f"Total spent: ${total:,.2f} over {months} months.\n"
        for category, amount in by_category.head(6).items():
            percent = (amount / total) * 100
            summary += f"- {category}: ${amount:,.2f} ({percent:.1f}%)\n"
        prompt = f"""You are a personal finance advisor. The user asked for specific numbers.
Give a detailed breakdown with the actual figures and specific savings targets.
Keep it under 180 words.

{summary}"""
    else:
        top_cats = ", ".join(by_category.head(4).index.tolist())
        prompt = f"""You are a friendly personal finance advisor.
The user's top spending areas are: {top_cats}.
Give 3 short, high-level lifestyle tips to manage spending in these areas.
Do NOT mention any specific dollar amounts, numbers, or percentages — keep it conversational and encouraging.
Keep it under 120 words."""

    response = llm.invoke(prompt)

    return {
        "card_number": card_number,
        "ai_advice": response.content,
        "detailed": detailed
    }