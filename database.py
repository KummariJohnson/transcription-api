from pymongo import MongoClient
from bson.objectid import ObjectId
from dotenv import load_dotenv
import os

# Load .env file
load_dotenv(dotenv_path="main.env")

MONGO_URL = os.getenv("MONGO_URL")

client = MongoClient(MONGO_URL)
db = client["transcription_db"]
collection = db["transcriptions"]

def save_to_db(data):
    result = collection.insert_one(data)
    return str(result.inserted_id)

def fetch_from_db(doc_id):
    return collection.find_one({"_id": ObjectId(doc_id)}, {"_id": 0})
