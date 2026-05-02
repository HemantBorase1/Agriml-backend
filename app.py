from flask import Flask, request, jsonify
from flask_cors import CORS
from services.prediction_service import generate_report

app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return "ML API is running 🚀"

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()

    crop = data.get("crop")
    city = data.get("city")

    if not crop or not city:
        return jsonify({"error": "Missing crop or city"}), 400

    result = generate_report(crop, city)

    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)