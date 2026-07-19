# 🛒 AI-Powered E-commerce Sales Analytics

## 📌 Project Overview

AI-Powered E-commerce Sales Analytics is an end-to-end Data Analytics project that analyzes e-commerce sales data using Python, MySQL, Machine Learning, Flask, and Google Gemini AI. The project performs data preprocessing, SQL analysis, exploratory data analysis (EDA), revenue prediction, and AI-powered business insights through an interactive Flask web application.

---

## 🚀 Features

- Data Cleaning & Preprocessing
- Feature Engineering
- MySQL Database Integration
- SQL Analysis (20+ Queries)
- Exploratory Data Analysis (15+ Visualizations)
- Business KPI Dashboard
- Revenue Prediction using Machine Learning
- AI Business Insights using Google Gemini AI
- Interactive Flask Web Application

---

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- MySQL
- Flask
- HTML5
- CSS3
- Google Gemini API
- Git
- GitHub

---

## 📂 Project Structure

```text
AI-Powered-Ecommerce-Sales-Analytics/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/
│   ├── raw/
│   └── processed/
│       └── master_ecommerce_features.csv
│
├── models/
│   └── sales_prediction_model.pkl
│
├── python/
│   ├── data_cleaning.py
│   ├── feature_engineering.py
│   ├── eda.py
│   ├── sales_prediction.py
│   └── chatbot.py
│
├── reports/
│
├── sql/
│   └── queries.sql
│
├── static/
│   ├── css/
│   └── images/
│
├── templates/
│   ├── index.html
│   ├── dashboard.html
│   ├── prediction.html
│   ├── chatbot.html
│   ├── eda.html
│   └── about.html
│
└── images/
```

---

## ⚙️ Installation

### Clone the Repository

```bash
git clone https://github.com/Anvitha-Ramagiri/AI-Powered-Ecommerce-Sales-Analytics.git
```

### Navigate to the Project Folder

```bash
cd AI-Powered-Ecommerce-Sales-Analytics
```

### Create a Virtual Environment

```bash
python -m venv venv
```

### Activate the Virtual Environment

**Windows**

```bash
venv\Scripts\activate
```

**Linux/macOS**

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run the Flask Application

```bash
python app.py
```

Open your browser and visit:

```
http://127.0.0.1:5000
```

---

## 📊 Dashboard Features

- Total Revenue
- Total Orders
- Total Customers
- Average Review Score
- Revenue by Product Category
- Revenue by State
- Monthly Revenue Analysis
- Payment Method Distribution
- Top Customers
- Top Sellers

---

## 🤖 AI Business Chatbot

The application integrates Google Gemini AI to answer business-related questions and generate insights from the e-commerce dataset.

### Example Questions

- Summarize this dataset.
- Which state generated the highest revenue?
- Which payment method is the most popular?
- What are the top-selling product categories?
- Give business recommendations.
- Suggest strategies to increase sales.

---

## 📈 Machine Learning

### Model

- Random Forest Regressor
The trained model (`sales_prediction_model.pkl`) is not included in this repository because it exceeds GitHub's file size limit.

To generate the model:

```bash
python python/sales_prediction.py
```

This will train the model and create:

```
models/sales_prediction_model.pkl
```

### Target Variable

- Revenue

### Input Features

- Price
- Freight Value
- Review Score
- Delivery Days

---

## 📊 Exploratory Data Analysis

The project includes 15+ visualizations, including:

- Revenue by Category
- Revenue by State
- Monthly Revenue Trend
- Quarterly Revenue
- Payment Method Distribution
- Review Score Distribution
- Delivery Days Distribution
- Top Customers
- Top Sellers
- Price Distribution
- Freight Distribution
- Revenue by Weekday
- High Value Orders
- Correlation Matrix

---

## 🌐 Web Application Pages

- Home
- Dashboard
- Revenue Prediction
- AI Chatbot
- EDA Gallery
- About

---

## 👩‍💻 Author

**Anvitha Ramagiri**

---

## ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub.