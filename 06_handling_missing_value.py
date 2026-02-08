from flask import Flask,request,render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("05_home.html")

@app.route("/predict", methods=["POST"])
def predict():
    try:
        age = float(request.form["age"])
        salary = float(request.form["salary"])
        exp = float(request.form["experience"])
    except:
        return "Please enter valid numbers"

    return f"Inputs OK: {age}, {salary}, {exp}"

if __name__ == "__main__":
    app.run(debug=True)
