from fastapi import FastAPI, Form, UploadFile, File, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime

from app.database import users, messages, groups, stories, follows, notifications
from app.auth import hash_password, verify_password
from app.cloudinary_config import upload_image
from app.websocket.chat_socket import connect_user, disconnect_user, send_to_user

app = FastAPI()

# ---------------- CORS ----------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------------- AUTH ----------------
@app.post("/signup")
def signup(phone: str = Form(...), password: str = Form(...)):
    if users.find_one({"phone": phone}):
        return {"success": False}

    users.insert_one({
        "phone": phone,
        "password": hash_password(password),
        "followers": []
    })

    return {"success": True}


@app.post("/login")
def login(phone: str = Form(...), password: str = Form(...)):
    user = users.find_one({"phone": phone})

    if not user:
        return {"success": False}

    if not verify_password(password, user["password"]):
        return {"success": False}

    return {"success": True}


# ---------------- USERS ----------------
@app.get("/users")
def get_users():
    return [{"id": u["phone"], "name": u["phone"]} for u in users.find({}, {"_id": 0})]


# ---------------- SEARCH ----------------
@app.get("/search")
def search(q: str):
    result = users.find({"phone": {"$regex": q}})
    return [{"id": u["phone"]} for u in result]


# ---------------- FOLLOW ----------------
@app.post("/follow")
def follow(user: str = Form(...), target: str = Form(...)):
    follows.insert_one({"user": user, "target": target})

    notifications.insert_one({
        "to": target,
        "type": "follow",
        "from": user,
        "time": datetime.now()
    })

    return {"success": True}


# ---------------- NOTIFICATIONS ----------------
@app.get("/notifications/{user}")
def get_notifications(user: str):
    data = list(notifications.find({"to": user}, {"_id": 0}))
    return data


# ---------------- GROUP ----------------
@app.post("/group")
def create_group(name: str = Form(...), members: str = Form(...)):
    member_list = members.split(",")

    groups.insert_one({
        "name": name,
        "members": member_list
    })

    return {"success": True}


@app.get("/groups/{user}")
def get_groups(user: str):
    result = groups.find({"members": user})
    return [{"name": g["name"], "members": g["members"]} for g in result]


# ---------------- STORIES ----------------
@app.post("/story")
async def add_story(user: str = Form(...), file: UploadFile = File(...)):
    url = upload_image(await file.read())

    stories.insert_one({
        "user": user,
        "image": url,
        "time": datetime.now()
    })

    return {"success": True}


@app.get("/stories")
def get_stories():
    return list(stories.find({}, {"_id": 0}))


# ---------------- EMOTION ----------------
@app.post("/predict")
async def predict(text: str = Form(""), image: str = Form(None)):

    text_lower = text.lower()

    if "happy" in text_lower or "khush" in text_lower:
        emotion = "😊"
    elif "sad" in text_lower:
        emotion = "😢"
    elif "angry" in text_lower:
        emotion = "😡"
    else:
        emotion = "😐"

    return {"final_emotion": emotion}


# ---------------- WEBSOCKET ----------------
@app.websocket("/ws/{user_id}")
async def websocket_endpoint(websocket: WebSocket, user_id: str):

    await connect_user(user_id, websocket)

    try:
        while True:
            data = await websocket.receive_json()

            data["time"] = datetime.now()

            messages.insert_one(data)

            to = data.get("to")
            await send_to_user(to, data)

    except WebSocketDisconnect:
        disconnect_user(user_id)