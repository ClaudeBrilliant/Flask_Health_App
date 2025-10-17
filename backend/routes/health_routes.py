from flask import Blueprint, request, jsonify
import joblib, pandas as pd
from db.models import db, HealthReading

health_bp = Blueprint("health", __name__)

MODEL_PATH = "backend/ai/anomaly_model.pkl"
model = joblib.load(MODEL_PATH)

@health_bp.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()
    if not data or "heart_rate" not in data or "blood_oxygen" not in data:
        return jsonify({"error": "Missing fields"}), 400

    df = pd.DataFrame([data])
    prediction = model.predict(df)[0]
    status = "Anomaly" if prediction == -1 else "Normal"

    # Save to DB
    reading = HealthReading(
        heart_rate=data["heart_rate"],
        blood_oxygen=data["blood_oxygen"],
        status=status,
    )
    db.session.add(reading)
    db.session.commit()

    return jsonify({
        "heart_rate": data["heart_rate"],
        "blood_oxygen": data["blood_oxygen"],
        "status": status
    })
