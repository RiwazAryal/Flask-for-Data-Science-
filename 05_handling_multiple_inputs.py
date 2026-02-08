from flask import Flask, render_template, request

app = Flask(__name__)
@app.route("/")
def home():
    return render_template("05_home.html")

@app.route("/predict", methods=["POST"])
def predict():
    age = float(request.form["age"])
    salary = float(request.form["salary"])
    exp = float(request.form["experience"])

    features = [age, salary, exp]
    return f"Features received: {features}"


if __name__ == "__main__":
    app.run(debug=True)
