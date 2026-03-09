from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

high_score = 0

@app.route("/score", methods=["GET", "POST"])
def score():
    global high_score
    if request.method == "POST":
        data = request.get_json()
        score = data.get("score", 0)
        if score > high_score:
            high_score = score
        return jsonify({"message": "Score recebido", "high_score": high_score})
    else:
        return jsonify({"high_score": high_score})

@app.route("/")
def home():
    return "<h1>Backend do TRON Snake rodando!</h1>"

if __name__ == "__main__":
    app.run(debug=True, port=8000)