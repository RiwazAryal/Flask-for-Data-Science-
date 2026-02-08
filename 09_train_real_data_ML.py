from flask import Flask, render_template, request
import joblib

app = Flask(__name__)

# Load trained model
model = joblib.load("student_score_model.pkl")

@app.route("/")
def home():
    return render_template("07_home.html")

@app.route("/predict", methods=["POST"])
def predict():
    try:
        study = float(request.form["study"])
        sleep = float(request.form["sleep"])
        attendance = float(request.form["attendance"])
    except ValueError:
        return render_template("index.html", error="Please enter valid numbers")

    # ML prediction (REAL)
    prediction = model.predict([[study, sleep, attendance]])

    # prediction is an array → take first value
    score = round(prediction[0], 2)

    return render_template("07_result.html", score=score)

if __name__ == "__main__":
    app.run(debug=True)


# Form Method  	Flask Access
# GET	    request.args
# POST	    request.form
