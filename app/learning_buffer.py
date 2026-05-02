import os
import base64
import uuid
from PIL import Image
import io

BASE_DIR = os.path.dirname(__file__)
BUFFER_DIR = os.path.join(BASE_DIR, "../emotion_ai/data/live_buffer")

os.makedirs(BUFFER_DIR, exist_ok=True)

def save_learning_sample(image_b64: str, label: str):
    if not image_b64 or not label:
        return

    label_dir = os.path.join(BUFFER_DIR, label)
    os.makedirs(label_dir, exist_ok=True)

    if "," in image_b64:
        image_b64 = image_b64.split(",")[1]

    img_bytes = base64.b64decode(image_b64)
    img = Image.open(io.BytesIO(img_bytes)).convert("RGB")

    filename = f"{uuid.uuid4().hex}.jpg"
    img.save(os.path.join(label_dir, filename), "JPEG")