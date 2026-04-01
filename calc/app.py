# Put your app in here.
from flask import Flask, request
from operations import add, sub, mult, div

app = Flask(__name__)

@app.route("/add")
def add_nums():
    a = int(request.args["a"])
    b = int(request.args["b"])
    return str(add(a, b))

@app.route("/sub")
def sub_nums():
    a = int(request.args["a"])
    b = int(request.args["b"])
    return str(sub(a, b))

@app.route("/mult")
def mult_nums():
    a = int(request.args["a"])
    b = int(request.args["b"])
    return str(mult(a, b))

@app.route("/div")
def div_nums():
    a = int(request.args["a"])
    b = int(request.args["b"])
    return str(div(a, b))

if __name__ == "__main__":
    app.run(debug=True)

