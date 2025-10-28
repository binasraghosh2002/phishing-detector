import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import joblib
from utils import extract_features

# Load dataset
data = pd.read_csv("urls_labels.csv")

X = []
y = []

# Extract features from each URL
for index, row in data.iterrows():
    features = extract_features(row["url"]).flatten()
    X.append(features)
    y.append(row["label"])

X = np.array(X)
y = np.array(y)

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train model
model = RandomForestClassifier(n_estimators=200, random_state=42)
model.fit(X_train, y_train)

# Evaluate
accuracy = model.score(X_test, y_test)
print(f"✅ Model trained successfully with accuracy: {accuracy * 100:.2f}%")

# Save model
joblib.dump(model, "phishing_model.pkl")
print("💾 Model saved as phishing_model.pkl")
