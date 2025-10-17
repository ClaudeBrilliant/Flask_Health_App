from flask import Blueprint, jsonify
from db.models import HealthReading

analytics_bp = Blueprint("analytics", __name__)

@analytics_bp.route("/analytics/data")
def analytics_data():
    readings = HealthReading.query.order_by(HealthReading.timestamp.desc()).limit(50).all()
    data = [
        {
            "timestamp": r.timestamp.strftime("%H:%M:%S"),
            "heart_rate": r.heart_rate,
            "blood_oxygen": r.blood_oxygen,
            "status": r.status
        } for r in readings
    ]
    return jsonify(data[::-1])  # reverse chronological order
