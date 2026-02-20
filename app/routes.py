from flask import Blueprint, request, jsonify
from .model_loader import load_model
from .utils import validate_input

main = Blueprint("main", __name__)

model = load_model()

@main.route("/")
def home():
    return "ML Model API is running"

@main.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()

    if not validate_input(data):
        return jsonify({"error": "Invalid input"}), 400

    features = data["features"]
    prediction = model.predict([features])

    return jsonify({"prediction": int(prediction[0])})