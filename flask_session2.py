import flask
from flask import Flask
app = Flask(__name__)
@app.route('/')
def greet():
    return "Hello , welcome to Flask"
@app.route('/addition',methods=['GET'])
def addition():
    A=10
    B=20
    return str(A+B)
if __name__ == "__main__":
   app.run(debug=True)