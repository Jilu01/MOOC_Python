# Crop Yield Regression Project -synthetic dataset
# IMPORTANT: This dataset is synthetic for academic practice, not official farm data.

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

df = pd.read_csv("E:\mooc project\crop_yield_regression_dataset.csv")
print("First 5 rows:\n", df.head())
print("\nDataset shape:", df.shape)
print("\nMissing values:\n", df.isnull().sum())
df = df.drop_duplicates().copy()

numeric_features = [
    "nitrogen", "phosphorus", "potassium", "soil_ph",
    "temperature_c", "rainfall_mm", "humidity_pct"
]
categorical_features = ["crop"]
X = df[numeric_features + categorical_features]
y = df["yield_tonnes_per_hectare"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42
)

preprocessor = ColumnTransformer(transformers=[
    ("numeric", SimpleImputer(strategy="median"), numeric_features),
    ("crop", Pipeline(steps=[
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("encoder", OneHotEncoder(handle_unknown="ignore"))
    ]), categorical_features)
])

model = Pipeline(steps=[
    ("preprocess", preprocessor),
    ("regressor", RandomForestRegressor(n_estimators=150, random_state=42, n_jobs=-1))
])
model.fit(X_train, y_train)
predictions = model.predict(X_test)

mae = mean_absolute_error(y_test, predictions)
rmse = np.sqrt(mean_squared_error(y_test, predictions))
r2 = r2_score(y_test, predictions)

print("\n=== REGRESSION RESULTS ===")
print("MAE:", round(mae, 3), "tonnes/hectare")
print("RMSE:", round(rmse, 3), "tonnes/hectare")
print("R2 score:", round(r2, 4))

# Chart 1: Yield distribution
plt.figure(figsize=(9, 5))
df["yield_tonnes_per_hectare"].plot(kind="hist", bins=30, edgecolor="black")
plt.title("Crop Yield Distribution")
plt.xlabel("Yield (tonnes per hectare)")
plt.ylabel("Frequency")
plt.tight_layout()
plt.show()

# Chart 2: Rainfall vs yield
plt.figure(figsize=(9, 5))
plt.scatter(df["rainfall_mm"], df["yield_tonnes_per_hectare"], alpha=0.35)
plt.title("Rainfall vs Crop Yield")
plt.xlabel("Rainfall (mm)")
plt.ylabel("Yield (tonnes per hectare)")
plt.tight_layout()
plt.show()

# Chart 3: Yield by crop box plot

# Get crop names in alphabetical order
crop_order = sorted(df["crop"].dropna().unique())

# Prepare yield values for each crop
box_data = [
    df.loc[df["crop"] == c, "yield_tonnes_per_hectare"].dropna()
    for c in crop_order
]

# Create the box plot
plt.figure(figsize=(11, 5))
plt.boxplot(box_data, tick_labels=crop_order)

plt.title("Yield Comparison by Crop")
plt.xlabel("Crop")
plt.ylabel("Yield (tonnes per hectare)")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()

# Chart 4: Actual vs predicted yield
plt.figure(figsize=(7, 6))
plt.scatter(y_test, predictions, alpha=0.4)
low = min(float(y_test.min()), float(predictions.min()))
high = max(float(y_test.max()), float(predictions.max()))
plt.plot([low, high], [low, high], linestyle="--")
plt.title("Actual vs Predicted Yield")
plt.xlabel("Actual yield (tonnes/hectare)")
plt.ylabel("Predicted yield (tonnes/hectare)")
plt.tight_layout()
plt.show()

# Chart 5: Residual plot
residuals = y_test.to_numpy() - predictions
plt.figure(figsize=(8, 5))
plt.scatter(predictions, residuals, alpha=0.4)
plt.axhline(y=0, linestyle="--")
plt.title("Regression Residual Plot")
plt.xlabel("Predicted yield (tonnes/hectare)")
plt.ylabel("Residual (actual - predicted)")
plt.tight_layout()
plt.show()

# Sample yield prediction
sample = pd.DataFrame([{
    "nitrogen": 90, "phosphorus": 45, "potassium": 40,
    "soil_ph": 6.5, "temperature_c": 27, "rainfall_mm": 800,
    "humidity_pct": 65, "crop": "Rice"
}])
print("\nEstimated yield:", round(model.predict(sample)[0], 2), "tonnes/hectare")
