import os
import numpy as np
import pickle

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

DATA_PATH = "dataset"

X = []
y = []

actions = ["HELLO", "THANKYOU", "YES", "NO", "PLEASE", "HELP"]

for action in actions:

    action_path = os.path.join(DATA_PATH, action)

    for file in os.listdir(action_path):

        if file.endswith(".npy"):

            data = np.load(
                os.path.join(action_path, file)
            )

            X.append(data)
            y.append(action)

X = np.array(X)
y = np.array(y)

print("Total Samples:", len(X))
print("Feature Size:", X.shape[1])

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

model = RandomForestClassifier(
    n_estimators=200,
    random_state=42
)

model.fit(X_train, y_train)

y_pred = model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)

print("\nAccuracy:", round(accuracy * 100, 2), "%")

print("\nClassification Report:\n")
print(classification_report(y_test, y_pred))

os.makedirs("models", exist_ok=True)

with open("models/sign_model.pkl", "wb") as f:
    pickle.dump(model, f)

print("\nModel saved successfully!")
print("Location: models/sign_model.pkl")