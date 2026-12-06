import os

from flask import Flask, send_from_directory
from flask_cors import CORS
from dotenv import load_dotenv

from database import check_connection
from routes.sensor_routes import sensor_bp

load_dotenv()

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FRONTEND_DIR = os.path.join(BASE_DIR, "..", "frontend")

app = Flask(
    __name__,
    static_folder=FRONTEND_DIR
)

CORS(app)

app.register_blueprint(
    sensor_bp,
    url_prefix="/api/sensors"
)


@app.route("/")
def home():
    return send_from_directory(FRONTEND_DIR, "index.html")


@app.route("/<path:filename>")
def frontend_files(filename):
    return send_from_directory(FRONTEND_DIR, filename)


@app.route("/api/health")
def health():
    return {"status": "running"}


if __name__ == "__main__":

    check_connection()

    port = int(os.getenv("PORT", 5000))

    app.run(
        host="0.0.0.0",
        port=port,
        debug=True
    )