import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

# Generate synthetic data
np.random.seed(42)
n_samples = 100
data = {
    'age': np.random.randint(20, 80, n_samples),
    'fever': np.random.choice([0, 1], n_samples, p=[0.7, 0.3]),
    'cough': np.random.choice([0, 1], n_samples, p=[0.6, 0.4]),
    'fatigue': np.random.choice([0, 1], n_samples, p=[0.5, 0.5]),
    'history_diabetes': np.random.choice([0, 1], n_samples, p=[0.8, 0.2]),
    'disease': np.random.choice([0, 1], n_samples, p=[0.9, 0.1])  # 0: No disease, 1: Disease
}
df = pd.DataFrame(data)

# Separate features (X) and target (y)
X = df[['age', 'fever', 'cough', 'fatigue', 'history_diabetes']]
y = df['disease']

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# Train a Random Forest Classifier model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Make predictions on the test set
y_pred = model.predict(X_test)

# Evaluate the model
accuracy = accuracy_score(y_test, y_pred)
print(f"Accuracy: {accuracy}")

print("Classification Report:")
print(classification_report(y_test, y_pred))

# Example prediction for a new patient
new_patient = pd.DataFrame({
    'age': [55],
    'fever': [1],
    'cough': [0],
    'fatigue': [1],
    'history_diabetes': [0]
})

probability = model.predict_proba(new_patient)[0, 1]  # Probability of having the disease
print(f"Probability of new patient having the disease: {probability:.4f}")