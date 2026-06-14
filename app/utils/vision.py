from __future__ import annotations
import cv2
import numpy as np
from PIL import Image, ImageDraw
from app.utils.resources import get_available_emoji_font

def draw_countdown(frame, seconds_left: int):
    cv2.putText(
        frame,
        f"Get ready! {seconds_left}s",
        (40, 55),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 0, 255),
        2,
        cv2.LINE_AA,
    )
    return frame

def add_emoji_to_frame(frame, emoji: str, x: int, y: int):
    font = get_available_emoji_font(42)
    if font is None:
        cv2.putText(frame, emoji, (x, y), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (255, 255, 255), 2)
        return frame

    pil_image = Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
    draw = ImageDraw.Draw(pil_image)
    draw.text((x, y), emoji, font=font, fill=(255, 255, 255))
    return cv2.cvtColor(np.array(pil_image), cv2.COLOR_RGB2BGR)
