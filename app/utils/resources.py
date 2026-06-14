from pathlib import Path
import cv2
from PIL import ImageFont
from app.config import CASCADE_PATH, EMOJI_FONT_CANDIDATES

def get_face_cascade() -> cv2.CascadeClassifier:
    cascade = cv2.CascadeClassifier(str(CASCADE_PATH))
    if cascade.empty():
        raise RuntimeError(f"Could not load Haar cascade from: {CASCADE_PATH}")
    return cascade

def get_available_emoji_font(size: int = 42):
    for font_path in EMOJI_FONT_CANDIDATES:
        if Path(font_path).exists():
            try:
                return ImageFont.truetype(font_path, size)
            except Exception:
                continue
    return None
