from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017")

db = client["ichat_db"]

users = db["users"]
messages = db["messages"]
groups = db["groups"]
stories = db["stories"]
follows = db["follows"]
notifications = db["notifications"]