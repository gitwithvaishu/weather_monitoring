from flask import Blueprint, request, jsonify
from datetime import datetime, timezone
from database import sensor_collection

sensor_bp = Blueprint("sensors", __name__)


@sensor_bp.route("/data", methods=["POST"])
def receive_sensor_data():

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid JSON body"}), 400

    temperature = data.get("temperature")
    humidity = data.get("humidity")

    if isinstance(temperature, bool) or isinstance(humidity, bool):
        return jsonify({"error": "Invalid sensor values"}), 400

    try:
        temperature = float(temperature)
        humidity = float(humidity)
    except (TypeError, ValueError):
        return jsonify({"error": "Temperature and humidity must be numbers"}), 400

    if not (-40 <= temperature <= 80):
        return jsonify({"error": "Temperature out of range"}), 400

    if not (0 <= humidity <= 100):
        return jsonify({"error": "Humidity out of range"}), 400

    source = data.get("source", "hardware")
    device_id = data.get("deviceId", "ESP32_001")

    if source not in ["simulation", "hardware"]:
        return jsonify({"error": "Invalid source"}), 400

    if not isinstance(device_id, str) or not device_id.strip():
        return jsonify({"error": "Invalid device ID"}), 400

    reading = {
        "temperature": temperature,
        "humidity": humidity,
        "source": source,
        "deviceId": device_id,
        "timestamp": datetime.now(timezone.utc)
    }

    sensor_collection.insert_one(reading)

    return jsonify({
        "message": "Sensor data saved successfully",
        "data": {
            "temperature": temperature,
            "humidity": humidity,
            "source": source,
            "deviceId": device_id,
            "timestamp": reading["timestamp"].isoformat()
        }
    }), 201


@sensor_bp.route("/latest", methods=["GET"])
def get_latest_reading():

    reading = sensor_collection.find_one(
        {},
        sort=[("timestamp", -1)]
    )

    if not reading:
        return jsonify({"message": "No sensor data available"}), 404

    return jsonify({
        "temperature": reading["temperature"],
        "humidity": reading["humidity"],
        "source": reading["source"],
        "deviceId": reading["deviceId"],
        "timestamp": reading["timestamp"].isoformat()
    })


@sensor_bp.route("/history", methods=["GET"])
def get_sensor_history():

    try:
        limit = int(request.args.get("limit", 50))
    except ValueError:
        return jsonify({"error": "Limit must be an integer"}), 400

    if not 1 <= limit <= 500:
        return jsonify({"error": "Limit must be between 1 and 500"}), 400

    readings = list(
        sensor_collection.find(
            {},
            {"_id": 0}
        ).sort("timestamp", -1).limit(limit)
    )

    for reading in readings:
        reading["timestamp"] = reading["timestamp"].isoformat()

    return jsonify(readings)