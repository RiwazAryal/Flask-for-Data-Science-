import pandas as pd
from sklearn.linear_model import LinearRegression
import joblib

# Create dataset
data = {
    "study": [1, 2, 3, 4, 5, 6, 7, 8],
    "sleep": [4, 5, 6, 6, 7, 7, 8, 8],
    "attendance": [50, 60, 70, 75, 80, 85, 90, 95],
    "score": [40, 45, 55, 60, 65, 70, 80, 90]
}

df = pd.DataFrame(data)

X = df[["study", "sleep", "attendance"]]
y = df["score"]

# Train model
model = LinearRegression()
model.fit(X, y)

# Save model
joblib.dump(model, "student_score_model.pkl")

print("Model trained and saved!")

# loaded_model = joblib.load("student_score_model.pkl")
# print(loaded_model.predict([[5, 7, 80]]))
