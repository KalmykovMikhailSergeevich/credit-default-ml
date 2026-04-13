import sys
from pathlib import Path
project_root = Path(__file__).parent.parent
sys.path.append(str(project_root))
from flask import Flask, request, jsonify
from src.predict import load_model, predict

app = Flask(__name__)
model = load_model()

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"})

@app.route("/predict", methods=["POST"])
def make_prediction():
    data = request.get_json()

    if "features" not in data:
        return jsonify({"error": "No features provided"}), 400

    features = data["features"]

    pred, prob = predict(model, features)

    return jsonify({
        "prediction": pred,
        "probability": float(prob)
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)