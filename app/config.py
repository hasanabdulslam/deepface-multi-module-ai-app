from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
ASSETS_DIR = PROJECT_ROOT / "assets"
CASCADE_PATH = ASSETS_DIR / "cascade" / "haarcascade_frontalface_default.xml"

# Optional emoji font paths by platform
EMOJI_FONT_CANDIDATES = [
    "/System/Library/Fonts/Apple Color Emoji.ttc",  # macOS
    "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf",  # Linux
    "C:/Windows/Fonts/seguiemj.ttf",  # Windows
]
