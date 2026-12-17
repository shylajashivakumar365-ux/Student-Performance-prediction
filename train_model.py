import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import joblib
import os
from pathlib import Path
# Resolve project paths relative to this script
PROJECT_DIR = Path(__file__).resolve().parent.parent
DATASET_PATH = PROJECT_DIR / "dataset" / "student_data.csv"
MODEL_PATH = PROJECT_DIR / "model" / "student_model.pkl"

# Load student dataset
data = pd.read_csv(DATASET_PATH)

# Select input features and target
X = data[["study_hours", "attendance", "previous_marks"]]
y = data["performance"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train AI model
model = RandomForestClassifier(random_state=42)
model.fit(X_train, y_train)

# Check accuracy
predictions = model.predict(X_test)
accuracy = accuracy_score(y_test, predictions)

print("Model trained successfully!")
print("Accuracy:", accuracy * 100, "%")

# Save trained model
MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
joblib.dump(model, MODEL_PATH)

print("Model saved successfully!")
