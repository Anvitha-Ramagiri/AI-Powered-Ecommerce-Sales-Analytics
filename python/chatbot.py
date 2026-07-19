import pandas as pd
import google.generativeai as genai
from dotenv import load_dotenv
import os

# Load API Key
load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")

# Load Dataset
df = pd.read_csv("data/processed/master_ecommerce_features.csv")

print("=" * 60)
print("AI-POWERED E-COMMERCE ANALYTICS")
print("=" * 60)

print("\nDataset Loaded Successfully!")

# Create dataset summary
summary = f"""
Dataset Shape: {df.shape}

Columns:
{list(df.columns)}

Total Revenue:
{df['Revenue'].sum():,.2f}

Average Revenue:
{df['Revenue'].mean():,.2f}

Top 5 Categories:
{df.groupby('product_category_name_english')['Revenue'].sum().sort_values(ascending=False).head()}

Top 5 States:
{df.groupby('customer_state')['Revenue'].sum().sort_values(ascending=False).head()}

Average Review Score:
{df['review_score'].mean():.2f}

Average Delivery Days:
{df['Delivery_Days'].mean():.2f}
"""

while True:

    print("\nAsk any business question.")
    print("Type 'exit' to quit.\n")

    question = input("Question: ")

    if question.lower() == "exit":
        break

    prompt = f"""
You are a Senior Data Analyst.

Dataset Summary:

{summary}

Answer this question professionally:

{question}
"""

    response = model.generate_content(prompt)

    print("\nAI Insight:\n")
    print(response.text)