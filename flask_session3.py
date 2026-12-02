from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route('/')
def greet():
    return "Welcome to Addition API" 

@app.route('/addition')
def addition():
    num1 = request.args.get("num1", type=int)
    num2 = request.args.get("num2", type=int)

    if num1 is None or num2 is None:
        return jsonify({"error": "Please provide num1 and num2"}), 400

    return jsonify(num1 + num2) 

if __name__ == '__main__':
    app.run(debug=True)