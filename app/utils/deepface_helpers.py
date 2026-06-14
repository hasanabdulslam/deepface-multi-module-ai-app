from __future__ import annotations
from typing import Any, Dict
from deepface import DeepFace

def _normalize_result(result: Any) -> Dict[str, Any]:
    if isinstance(result, list) and result:
        result = result[0]
    return result if isinstance(result, dict) else {}

def analyze_age(face_frame) -> str:
    try:
        result = DeepFace.analyze(face_frame, actions=["age"], enforce_detection=False)
        data = _normalize_result(result)
        return str(data.get("age", "Unknown"))
    except Exception as exc:
        print(f"[Age Error] {exc}")
        return "Unknown"

def analyze_emotion(face_frame) -> str:
    try:
        result = DeepFace.analyze(face_frame, actions=["emotion"], enforce_detection=False)
        data = _normalize_result(result)
        return str(data.get("dominant_emotion", "neutral"))
    except Exception as exc:
        print(f"[Emotion Error] {exc}")
        return "unknown"

def emotion_to_emoji(emotion: str) -> str:
    mapping = {
        "happy": "😊",
        "sad": "😢",
        "angry": "😠",
        "surprise": "😲",
        "fear": "😨",
        "disgust": "🤢",
        "neutral": "😐",
    }
    return mapping.get(str(emotion).lower(), "🙂")
