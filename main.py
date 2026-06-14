from __future__ import annotations
import argparse
from app.dashboard import launch_dashboard
from app.modules.age_detection import run_age_detection
from app.modules.emotion_text import run_emotion_text
from app.modules.emotion_emoji import run_emotion_emoji
from app.modules.gesture_calculator import run_gesture_calculator

def main():
    parser = argparse.ArgumentParser(description="DeepFace Multi-Module AI Application")
    parser.add_argument(
        "--module",
        choices=["dashboard", "age", "emotion_text", "emotion_emoji", "calculator"],
        default="dashboard",
        help="Choose which module to launch."
    )
    args = parser.parse_args()

    if args.module == "dashboard":
        launch_dashboard()
    elif args.module == "age":
        run_age_detection()
    elif args.module == "emotion_text":
        run_emotion_text()
    elif args.module == "emotion_emoji":
        run_emotion_emoji()
    elif args.module == "calculator":
        run_gesture_calculator()

if __name__ == "__main__":
    main()
