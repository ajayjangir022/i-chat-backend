from fastapi import WebSocket
from datetime import datetime
from app.database import messages_collection

active_users = {}
last_seen = {}

async def connect_user(user_id: str, websocket: WebSocket):
    await websocket.accept()
    active_users[user_id] = websocket
    print(f"{user_id} online")

def disconnect_user(user_id: str):
    if user_id in active_users:
        del active_users[user_id]
        last_seen[user_id] = datetime.now().strftime("%H:%M")

async def send_to_user(user_id: str, message: dict):
    if user_id in active_users:
        await active_users[user_id].send_json(message)

async def send_to_group(group_id: str, message: dict):
    users = ["user1", "user2"]  # simple group
    for user in users:
        if user in active_users:
            await active_users[user].send_json(message)

async def save_message(data):
    messages_collection.insert_one(data)