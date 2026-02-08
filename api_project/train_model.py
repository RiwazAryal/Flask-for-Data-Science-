import joblib
from sklearn.linear_model import LinearRegression

# Fake student data
X = [
    [15, 2],   # hours studied, years of experience (dummy)
    [20, 3],
    [25, 4],
    [30, 5]
]

y = [40, 55, 70, 85]  # student scores

model = LinearRegression()
model.fit(X, y)

# Save model
joblib.dump(model, "student_score_model123.pkl")

print("Model trained and saved!")


# THIS FILE IS USED TO TRAIN MODEL AND SAVE IT USING JOBLIB 
