from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("07_home.html")

@app.route("/predict", methods=["POST"])
def predict():
    try:
        study = float(request.form["study"])
        sleep = float(request.form["sleep"])
        attendance = float(request.form["attendance"])
    except:
        return "Please enter valid numbers"

    # FAKE prediction logic
    score = (study * 5) + (sleep * 2) + (attendance * 0.3)

    return render_template("07_result.html", score=round(score, 2))

if __name__ == "__main__":
    app.run(debug=True)
