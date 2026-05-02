import os
import numpy as np
import cv2
from tensorflow.keras.models import load_model

# ----- paths -----
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "emotion_ai", "models", "emotion_cnn.h5")

# ----- load model once -----
model = load_model(MODEL_PATH)

EMOTIONS = ["angry", "disgust", "fear", "happy", "neutral", "sad", "surprise"]

def preprocess_image(image_np: np.ndarray) -> np.ndarray:
    """
    numpy image -> model input
    """
    gray = cv2.cvtColor(image_np, cv2.COLOR_RGB2GRAY)
    resized = cv2.resize(gray, (48, 48))
    normalized = resized / 255.0
    reshaped = normalized.reshape(1, 48, 48, 1)
    return reshaped


def predict_emotion(image_np: np.ndarray) -> dict:
    """
    CNN prediction
    """
    processed = preprocess_image(image_np)
    preds = model.predict(processed)[0]

    emotion_index = int(np.argmax(preds))
    confidence = float(preds[emotion_index])

    return {
        "emotion": EMOTIONS[emotion_index],
        "confidence": round(confidence, 3),
        "scores": {EMOTIONS[i]: float(preds[i]) for i in range(len(EMOTIONS))}
    }