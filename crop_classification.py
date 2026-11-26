# Crop Classification Project -synthetic dataset
# IMPORTANT: This dataset is synthetic for academic practice, not official farm data.

import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, ConfusionMatrixDisplay

df = pd.read_csv("E:\mooc project\crop_classification_dataset.csv")
print("First 5 rows:\n", df.head())
print("\nDataset shape:", df.shape)
print("\nMissing values:\n", df.isnull().sum())

# Remove exact duplicates if any exist in the file.
df = df.drop_duplicates().copy()

features = [
    "nitrogen", "phosphorus", "potassium", "soil_ph",
    "temperature_c", "rainfall_mm", "humidity_pct"
]
X = df[features]
y = df["crop"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42, stratify=y
)

model = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="median")),
    ("classifier", RandomForestClassifier(n_estimators=150, random_state=42, n_jobs=-1))
])
model.fit(X_train, y_train)
predictions = model.predict(X_test)

print("\n=== CLASSIFICATION RESULTS ===")
print("Accuracy:", round(accuracy_score(y_test, predictions), 4))
print("\nClassification report:\n",
      classification_report(y_test, predictions, zero_division=0))

# Chart 1: Crop counts
plt.figure(figsize=(10, 5))
df["crop"].value_counts().plot(kind="bar")
plt.title("Number of Records per Crop")
plt.xlabel("Crop")
plt.ylabel("Records")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()

# Chart 2: Numeric feature correlation heatmap
corr = df.select_dtypes(include="number").corr()
plt.figure(figsize=(9, 6))
img = plt.imshow(corr, interpolation="nearest", aspect="auto")
plt.colorbar(img, label="Correlation")
plt.xticks(range(len(corr.columns)), corr.columns, rotation=45, ha="right")
plt.yticks(range(len(corr.columns)), corr.columns)
plt.title("Correlation Heatmap")
plt.tight_layout()
plt.show()

# Chart 3: Confusion matrix
ConfusionMatrixDisplay.from_predictions(
    y_test, predictions, xticks_rotation=45, colorbar=False
)
plt.title("Crop Classification Confusion Matrix")
plt.tight_layout()
plt.show()

# Sample crop prediction
sample = pd.DataFrame([{
    "nitrogen": 90, "phosphorus": 45, "potassium": 40,
    "soil_ph": 6.5, "temperature_c": 27, "rainfall_mm": 800,
    "humidity_pct": 65
}])
print("\nPredicted crop for sample:", model.predict(sample)[0])
