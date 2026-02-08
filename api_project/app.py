import os
import joblib
from flask import Flask, request, jsonify

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "student_score_model123.pkl")

model = joblib.load(MODEL_PATH)

@app.route("/predict", methods=["POST"])
def predict():
    data = request.json

    hours = data["hours"]
    experience = data["experience"]

    prediction = model.predict([[hours, experience]])

    return jsonify({
        "predicted_score": round(prediction[0], 2)
    })

if __name__ == "__main__":
    app.run(debug=True)


# __file__ → means the current Python file you are running.

# os.path.abspath(__file__) → gives the full path of that file.

# os.path.dirname(...) → gives the folder where that file is. So BASE_DIR is your project folder.

# os.path.join(BASE_DIR, "student_score_model123.pkl") → makes the full path to the model file in the same folder.

# In short:

# BASE_DIR = folder of your script

# MODEL_PATH = full path to student_score_model123.pkl inside that folder
