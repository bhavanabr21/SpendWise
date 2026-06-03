# 💸 SpendWise — AI-Powered Spending Analyzer

A full-stack application that analyzes credit card transactions and delivers 
AI-generated financial insights through a conversational dashboard.

## Features
- Analyzes 1.3M+ transactions, breaking spending down by category
- Interactive doughnut chart visualization
- AI financial advisor (powered by Llama via Groq) with progressive disclosure — 
  high-level advice first, detailed figures on request
- Clean REST API built with FastAPI

## Tech Stack
Python · FastAPI · pandas · LangChain · Groq (Llama) · Chart.js

## Setup
1. `pip install -r requirements.txt`
2. Add your Groq API key to a `.env` file: `GROQ_API_KEY=your_key`
3. Download the dataset from [Kaggle](https://www.kaggle.com/datasets/priyamchoksi/credit-card-transactions-dataset) into `data/`
4. Run: `uvicorn main:app --reload`
5. Open `http://127.0.0.1:8000/dashboard`
