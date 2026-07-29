from pathlib import Path
import joblib
import pandas as pd

from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

# --------------------------------------------------
# Paths
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

DATASET_PATH = BASE_DIR / "datasets" / "disaster_dataset.csv"
MODEL_DIR = BASE_DIR / "models"
MODEL_PATH = MODEL_DIR / "severity_pipeline.pkl"

MODEL_DIR.mkdir(exist_ok=True)


df = pd.read_csv(DATASET_PATH)

X = df.drop(columns=["severity"])
y = df["severity"]


X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

pipeline = Pipeline([
    (
        "classifier",
        RandomForestClassifier(
            n_estimators=200,
            random_state=42
        )
    )
])

print("\nTraining Model...")

pipeline.fit(X_train, y_train)


predictions = pipeline.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print("\nAccuracy")
print("-" * 40)
print(f"{accuracy:.2%}")

print("\nClassification Report")
print("-" * 40)
print(classification_report(y_test, predictions))

print("\nConfusion Matrix")
print("-" * 40)
print(confusion_matrix(y_test, predictions))

# --------------------------------------------------
# Save Pipeline
# --------------------------------------------------

joblib.dump(pipeline, MODEL_PATH)

print("\nPipeline Saved Successfully")
print(f"Location : {MODEL_PATH}")