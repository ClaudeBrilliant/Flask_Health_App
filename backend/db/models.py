from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class HealthReading(db.Model):
    __tablename__ = "health_readings"

    id = db.Column(db.Integer, primary_key=True)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    heart_rate = db.Column(db.Float, nullable=False)
    blood_oxygen = db.Column(db.Float, nullable=False)
    status = db.Column(db.String(20), nullable=False)
