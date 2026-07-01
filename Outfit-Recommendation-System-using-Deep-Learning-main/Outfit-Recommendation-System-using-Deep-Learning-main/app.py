
from flask import Flask, request, jsonify, render_template
from model.recommender import get_recommendations

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/recommend", methods=["POST"])
def recommend():
    data = request.json
    user_id = int(data.get("user_id", 1))
    recs = get_recommendations(user_id)
    return jsonify({"result": recs})

if __name__ == "__main__":
    app.run(debug=True)
