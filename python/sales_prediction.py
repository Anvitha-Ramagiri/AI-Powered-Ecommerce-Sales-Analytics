import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

# ============================================
# Load Dataset
# ============================================

df = pd.read_csv("data/processed/master_ecommerce_features.csv")

print("=" * 50)
print("AI POWERED E-COMMERCE SALES PREDICTION")
print("=" * 50)

print("\nDataset Loaded Successfully!")
print("Original Shape :", df.shape)

# ============================================
# Select Required Columns
# ============================================

columns = [
    "price",
    "freight_value",
    "review_score",
    "Delivery_Days",
    "Revenue"
]

df = df[columns]

# ============================================
# Missing Values
# ============================================

print("\nMissing Values Before Cleaning")
print(df.isnull().sum())

# Remove rows where Revenue is missing
df = df.dropna(subset=["Revenue"])

# Fill missing feature values
df["price"] = df["price"].fillna(df["price"].median())
df["freight_value"] = df["freight_value"].fillna(df["freight_value"].median())
df["review_score"] = df["review_score"].fillna(df["review_score"].median())
df["Delivery_Days"] = df["Delivery_Days"].fillna(df["Delivery_Days"].median())

print("\nMissing Values After Cleaning")
print(df.isnull().sum())

print("\nDataset Shape After Cleaning")
print(df.shape)

# ============================================
# Features & Target
# ============================================

X = df[[
    "price",
    "freight_value",
    "review_score",
    "Delivery_Days"
]]

y = df["Revenue"]

# ============================================
# Train Test Split
# ============================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)

print("\nTraining Samples :", len(X_train))
print("Testing Samples :", len(X_test))

# ============================================
# Train Model
# ============================================

model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

print("\nModel Trained Successfully!")

# ============================================
# Predictions
# ============================================

y_pred = model.predict(X_test)

# ============================================
# Evaluation
# ============================================

mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
rmse = mse ** 0.5
r2 = r2_score(y_test, y_pred)

print("\n==============================")
print("MODEL PERFORMANCE")
print("==============================")

print("MAE :", round(mae,2))
print("MSE :", round(mse,2))
print("RMSE :", round(rmse,2))
print("R2 Score :", round(r2,4))

# ============================================
# Feature Importance
# ============================================

importance = pd.DataFrame({
    "Feature": X.columns,
    "Importance": model.feature_importances_
})

importance = importance.sort_values(
    by="Importance",
    ascending=False
)

print("\n==============================")
print("FEATURE IMPORTANCE")
print("==============================")

print(importance)

importance.to_csv(
    "reports/feature_importance.csv",
    index=False
)

# ============================================
# Save Model
# ============================================

joblib.dump(
    model,
    "models/sales_prediction_model.pkl"
)

print("\nModel Saved Successfully!")

# ============================================
# Sample Prediction
# ============================================

sample = pd.DataFrame({
    "price": [250],
    "freight_value": [35],
    "review_score": [5],
    "Delivery_Days": [4]
})

prediction = model.predict(sample)

print("\nPredicted Revenue")
print(round(prediction[0],2))

# ============================================
# Actual vs Predicted
# ============================================

results = pd.DataFrame({
    "Actual": y_test.values,
    "Predicted": y_pred
})

results.to_csv(
    "reports/predictions.csv",
    index=False
)

print("\nPrediction report saved successfully!")

print("\nProject Completed Successfully!")