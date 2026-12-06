import requests
import random
import time
import os

API_URL = os.getenv(
    "API_URL",
    "http://127.0.0.1:5000/api/sensors/data"
)

temperature = 28.0
humidity = 60.0

while True:

    temperature += random.uniform(-0.5, 0.5)
    humidity += random.uniform(-1.5, 1.5)

    temperature = max(20, min(40, temperature))
    humidity = max(30, min(90, humidity))

    sensor_data = {
        "temperature": round(temperature, 2),
        "humidity": round(humidity, 2),
        "source": "simulation",
        "deviceId": "ESP32_001"
    }

    try:

        response = requests.post(
            API_URL,
            json=sensor_data,
            timeout=5
        )

        print("Sensor data:", sensor_data)
        print("Server response:", response.status_code)

    except requests.RequestException as error:

        print("Connection error:", error)

    time.sleep(2)