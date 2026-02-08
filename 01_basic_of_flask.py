from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello():
    return "<p> Hello world </p> "

@app.route("/about")
def about():
    return "<p> Hello this is about page </p> "

app.run(debug=True)