from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
from config import Config
from db.models import db
from routes.health_routes import health_bp
from routes.analytics_routes import analytics_bp

app = Flask(__name__, template_folder="templates", static_folder="static")
app.config.from_object(Config)
db.init_app(app)

app.register_blueprint(health_bp, url_prefix="/api")
app.register_blueprint(analytics_bp, url_prefix="/api")

@app.route("/")
def index():
    return render_template("dashboard.html")

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    print("🚀 Flask AI Health Monitoring running at http://127.0.0.1:5000")
    app.run(debug=True)
