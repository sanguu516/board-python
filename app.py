from flask import Flask

app = Flask(__name__)


# @문법을 데코레이터라고해 
@app.route("/")
def home():
    return "Hello, Flask!"

@app.route("/login")
def login():
    return "safsadf"


if __name__ == "__main__":
    app.run(debug=True)
