import os
import json
from datetime import datetime
from typing import List, Dict

BASE_DIR = os.path.dirname(__file__)
TIMELINE_FILE = os.path.join(BASE_DIR, "emotion_timeline.json")

# ensure file exists
if not os.path.exists(TIMELINE_FILE):
    with open(TIMELINE_FILE, "w") as f:
        json.dump([], f)

def save_emotion_event(emotion: str):
    event = {
        "emotion": emotion,
        "time": datetime.utcnow().isoformat()
    }

    with open(TIMELINE_FILE, "r+") as f:
        data = json.load(f)
        data.append(event)
        f.seek(0)
        json.dump(data[-500:], f, indent=2)  # last 500 events only

def get_emotion_timeline() -> List[Dict]:
    with open(TIMELINE_FILE, "r") as f:
        return json.load(f)