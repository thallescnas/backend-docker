import os

from pymongo import MongoClient

MONGO_URL = os.getenv("MONGO_URL")
DATABASE = os.getenv("DATABASE_NAME")

client = MongoClient(MONGO_URL)

db = client[DATABASE]

cars_collection = db["cars"]