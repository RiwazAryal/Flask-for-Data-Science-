from flask import Flask,render_template

app = Flask(__name__)

@app.route("/")
def hello():
    return render_template("02_home.html")



app.run(debug=True)