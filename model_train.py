import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report
import joblib

# ==============================
# STEP 1: Load and prepare data
# ==============================
data = pd.read_csv("dataset.csv")

# Rename target column for simplicity
data.rename(columns={'CLASS_LABEL': 'label'}, inplace=True)

# Split features and target
X = data.drop("label", axis=1)
y = data["label"]

# ==============================
# STEP 2: Split dataset
# ==============================
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# ==============================
# STEP 3: Train model
# ==============================
model = RandomForestClassifier(
    n_estimators=100, random_state=42
)
model.fit(X_train, y_train)

# ==============================
# STEP 4: Evaluate model
# ==============================
accuracy = model.score(X_test, y_test)
print(f"✅ Model trained successfully with accuracy: {accuracy * 100:.2f}%")

# Print detailed report
y_pred = model.predict(X_test)
print("\n📊 Classification Report:\n")
print(classification_report(y_test, y_pred))

# ==============================
# STEP 5: Save model
# ==============================
joblib.dump(model, "phishing_model.pkl")
print("\n📁 Model saved as phishing_model.pkl")
