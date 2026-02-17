from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "Backend running"

@app.route("/submit", methods=["POST"])
def submit():
    # accept form OR json
    data = request.get_json(silent=True) or request.form

    name = data.get("name")
    age = data.get("age")

    if int(age) >= 18:
        msg = f"Welcome {name}, you are eligible."
    else:
        msg = f"Sorry {name}, you are not eligible."

    return jsonify({"message": msg})

app.run(host="0.0.0.0", port=5000)
