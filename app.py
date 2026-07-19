from flask import Flask, render_template, request
import pandas as pd
import joblib
import os
import google.generativeai as genai
from dotenv import load_dotenv

# ==========================================
# Flask App
# ==========================================

app = Flask(__name__)

# ==========================================
# Load Environment Variables
# ==========================================

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if api_key:
    genai.configure(api_key=api_key)
    gemini_model = genai.GenerativeModel("gemini-2.5-flash")
else:
    gemini_model = None

# ==========================================
# Load Dataset
# ==========================================

df = pd.read_csv("data/processed/master_ecommerce_features.csv")

print("Dataset Loaded Successfully")

# ==========================================
# Load Machine Learning Model
# ==========================================

ml_model = joblib.load("models/sales_prediction_model.pkl")

print("ML Model Loaded Successfully")

# ==========================================
# Dashboard KPIs
# ==========================================

TOTAL_REVENUE = round(df["Revenue"].sum(),2)
TOTAL_ORDERS = df["order_id"].nunique()
TOTAL_CUSTOMERS = df["customer_id"].nunique()
AVERAGE_REVIEW = round(df["review_score"].mean(),2)
AVERAGE_DELIVERY = round(df["Delivery_Days"].mean(),2)

# ==========================================
# Home Page
# ==========================================

@app.route("/")
def home():

    return render_template("index.html")

# ==========================================
# Dashboard
# ==========================================

@app.route("/dashboard")
def dashboard():

    top_categories = (
        df.groupby("product_category_name_english")["Revenue"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    top_states = (
        df.groupby("customer_state")["Revenue"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    payment = df["payment_type"].value_counts()

    return render_template(

        "dashboard.html",

        revenue=TOTAL_REVENUE,

        orders=TOTAL_ORDERS,

        customers=TOTAL_CUSTOMERS,

        review=AVERAGE_REVIEW,

        delivery=AVERAGE_DELIVERY,

        categories=top_categories,

        states=top_states,

        payment=payment

    )

# ==========================================
# Helper Function
# ==========================================

def dataset_summary():

    summary = f"""

Dataset Shape

{df.shape}

Columns

{list(df.columns)}

Total Revenue

{TOTAL_REVENUE}

Total Orders

{TOTAL_ORDERS}

Total Customers

{TOTAL_CUSTOMERS}

Average Review Score

{AVERAGE_REVIEW}

Average Delivery Days

{AVERAGE_DELIVERY}

Payment Methods

{df['payment_type'].value_counts().to_string()}

Top Categories

{df.groupby('product_category_name_english')['Revenue'].sum().sort_values(ascending=False).head(10).to_string()}

Revenue by State

{df.groupby('customer_state')['Revenue'].sum().sort_values(ascending=False).head(10).to_string()}

Top Customers

{df.groupby('customer_id')['Revenue'].sum().sort_values(ascending=False).head(10).to_string()}

Top Sellers

{df.groupby('seller_id')['Revenue'].sum().sort_values(ascending=False).head(10).to_string()}

"""

    return summary

# ==========================================
# Revenue Prediction
# ==========================================

@app.route("/predict", methods=["GET", "POST"])
def predict():

    prediction = None

    if request.method == "POST":

        price = float(request.form["price"])
        freight = float(request.form["freight"])
        review = float(request.form["review"])
        delivery = float(request.form["delivery"])

        sample = pd.DataFrame({

            "price":[price],

            "freight_value":[freight],

            "review_score":[review],

            "Delivery_Days":[delivery]

        })

        prediction = round(ml_model.predict(sample)[0],2)

    return render_template(
        "prediction.html",
        prediction=prediction
    )


# ==========================================
# AI Chatbot
# ==========================================

@app.route("/chatbot", methods=["GET","POST"])
def chatbot():

    answer = ""

    if request.method == "POST":

        question = request.form["question"].lower()

        # ============================
        # Pandas Answers
        # ============================

        if "total revenue" in question:

            answer = f"Total Revenue : ₹ {TOTAL_REVENUE:,.2f}"

        elif "total orders" in question:

            answer = f"Total Orders : {TOTAL_ORDERS}"

        elif "total customers" in question:

            answer = f"Total Customers : {TOTAL_CUSTOMERS}"

        elif "average review" in question:

            answer = f"Average Review Score : {AVERAGE_REVIEW}"

        elif "delivery" in question:

            answer = f"Average Delivery Days : {AVERAGE_DELIVERY}"

        elif "payment" in question:

            payment = df["payment_type"].value_counts()

            answer = payment.to_string()

        elif "top categories" in question:

            category = (
                df.groupby(
                    "product_category_name_english"
                )["Revenue"]
                .sum()
                .sort_values(ascending=False)
                .head(10)
            )

            answer = category.to_string()

        elif "highest revenue state" in question or "top state" in question:

            state = (
                df.groupby("customer_state")["Revenue"]
                .sum()
                .sort_values(ascending=False)
                .head(10)
            )

            answer = state.to_string()

        elif "top customers" in question:

            customer = (
                df.groupby("customer_id")["Revenue"]
                .sum()
                .sort_values(ascending=False)
                .head(10)
            )

            answer = customer.to_string()

        elif "top sellers" in question:

            seller = (
                df.groupby("seller_id")["Revenue"]
                .sum()
                .sort_values(ascending=False)
                .head(10)
            )

            answer = seller.to_string()

        # ============================
        # Gemini AI
        # ============================

        else:

            if gemini_model is None:

                answer = "Gemini API Key Not Found."

            else:

                prompt = f"""

You are an expert Data Analyst.

Below is the business summary.

{dataset_summary()}

Answer the user's question professionally.

Question:

{question}

Provide recommendations wherever possible.

"""

                try:

                    response = gemini_model.generate_content(prompt)

                    answer = response.text

                except Exception as e:

                    answer = str(e)

    return render_template(

        "chatbot.html",

        answer=answer

    )

# ==========================================
# EDA Page
# ==========================================

@app.route("/eda")
def eda():

    images = [

        "top_categories.png",
        "revenue_state.png",
        "top_cities.png",
        "top_sellers.png",
        "payment_methods.png",
        "review_distribution.png",
        "monthly_revenue.png",
        "quarterly_revenue.png",
        "revenue_weekday.png",
        "delivery_days.png",
        "high_value_orders.png",
        "top_customers.png",
        "price_distribution.png",
        "freight_distribution.png",
        "correlation_matrix.png"

    ]

    return render_template(
        "eda.html",
        images=images
    )


# ==========================================
# About Page
# ==========================================

@app.route("/about")
def about():

    project = {

        "title":"AI Powered E-commerce Sales Analytics",

        "author":"Anvitha Ramagiri",

        "tools":[

            "Python",

            "Pandas",

            "NumPy",

            "Matplotlib",

            "Scikit-Learn",

            "MySQL",

            "Flask",

            "Google Gemini AI"

        ],

        "description":

        """
        This project performs end-to-end e-commerce sales analysis.

        Features include:

        • Data Cleaning

        • Feature Engineering

        • SQL Analysis

        • Exploratory Data Analysis

        • Machine Learning Sales Prediction

        • AI Powered Business Insights

        • Interactive Flask Dashboard

        """

    }

    return render_template(
        "about.html",
        project=project
    )


# ==========================================
# Error Page
# ==========================================

@app.errorhandler(404)
def page_not_found(error):

    return "<h2>404 - Page Not Found</h2>",404


# ==========================================
# Run Flask
# ==========================================

if __name__ == "__main__":

    app.run(
        debug=True,
        host="127.0.0.1",
        port=5000
    )


