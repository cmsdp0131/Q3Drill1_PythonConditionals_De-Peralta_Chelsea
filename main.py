from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return open("index.html").read()

@app.route("/check", methods=["POST"])
def check_grade():
    data = request.get_json()
    grade = int(data["grade"])

    if grade >= 75:
        result = "Passed ✅"
    else:
        result = "Failed ❌"

    return jsonify({"result": result})

if __name__ == "__main__":
    app.run(debug=True)
