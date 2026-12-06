import os

from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")
DATABASE_NAME = os.getenv("DATABASE_NAME")

client = MongoClient(
    MONGO_URI,
    serverSelectionTimeoutMS=5000
)

db = client[DATABASE_NAME]

sensor_collection = db["sensor_readings"]


def check_connection():
    try:
        client.admin.command("ping")
        print("MongoDB connected successfully!")
    except Exception as error:
        print("MongoDB connection failed:", error)
        raise