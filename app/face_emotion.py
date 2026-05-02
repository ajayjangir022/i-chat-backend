import base64
import io
from typing import Dict, Any
import numpy as np
from PIL import Image
from deepface import DeepFace
from transformers import pipeline
from collections import deque, Counter

# ✅ Smooth buffer
EMOTION_BUFFER = deque(maxlen=5)

def smooth_emotion(new_emotion: str) -> str:
    if not new_emotion:
        return "neutral"
    EMOTION_BUFFER.append(new_emotion)
    return Counter(EMOTION_BUFFER).most_common(1)[0][0]


# ✅ Load Text Emotion Model (once)
TEXT_EMOTION_MODEL = pipeline(
    "text-classification",
    model="j-hartmann/emotion-english-distilroberta-base",
    top_k=None
)

def decode_image(image_b64: str) -> np.ndarray:
    if not image_b64:
        return None

    if "," in image_b64:
        image_b64 = image_b64.split(",")[1]

    img_bytes = base64.b64decode(image_b64)
    img = Image.open(io.BytesIO(img_bytes)).convert("RGB")
    return np.array(img)


def predict_face_emotion(image_b64: str):
    try:
        img = decode_image(image_b64)
        if img is None:
            return "neutral", {}

        result = DeepFace.analyze(img, actions=["emotion"], enforce_detection=False)

        if isinstance(result, list):
            result = result[0]

        label = result.get("dominant_emotion", "neutral")
        scores = result.get("emotion", {})

        # ✅ convert numpy types -> python float
        safe_scores = {k: float(v) for k, v in scores.items()}

        return label, safe_scores
    except Exception as e:
        return "neutral", {"error": str(e)}


def predict_text_emotion(text: str):
    if not text or len(text.strip()) < 2:
        return "neutral", {}

    results = TEXT_EMOTION_MODEL(text)[0]  # list of dicts
    best = max(results, key=lambda x: x["score"])

    scores = {r["label"]: float(round(r["score"], 3)) for r in results}
    return best["label"], scores


def predict_hybrid_emotion(image_b64: str, text: str) -> Dict[str, Any]:
    face_label, face_scores = predict_face_emotion(image_b64)
    text_label, text_scores = predict_text_emotion(text)

    # ✅ Hybrid logic
    final = face_label if face_label != "neutral" else text_label
    if not final:
        final = "neutral"

    final = smooth_emotion(final)

    return {
        "final_emotion": final,
        "face_emotion": face_label,
        "text_emotion": text_label,
        "face_scores": face_scores,
        "text_scores": text_scores,
    }