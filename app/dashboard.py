from __future__ import annotations
import tkinter as tk
from tkinter import messagebox
from app.modules.age_detection import run_age_detection
from app.modules.emotion_text import run_emotion_text
from app.modules.emotion_emoji import run_emotion_emoji
from app.modules.gesture_calculator import run_gesture_calculator

def _safe_run(fn):
    try:
        fn()
    except Exception as exc:
        messagebox.showerror("Runtime Error", str(exc))

def launch_dashboard():
    root = tk.Tk()
    root.title("DeepFace Multi-Tool Dashboard")
    root.geometry("520x360")
    root.configure(bg="#f5f7fb")
    root.resizable(False, False)

    title = tk.Label(
        root,
        text="DeepFace Multi-Module AI App",
        font=("Helvetica", 18, "bold"),
        bg="#f5f7fb",
        fg="#1f3c88",
    )
    title.pack(pady=(24, 8))

    subtitle = tk.Label(
        root,
        text="Age Detection • Emotion Text • Emotion Emoji • Gesture Calculator",
        font=("Helvetica", 10),
        bg="#f5f7fb",
        fg="#4d5b7c",
    )
    subtitle.pack(pady=(0, 18))

    frame = tk.Frame(root, bg="#f5f7fb")
    frame.pack()

    button_style = dict(font=("Helvetica", 11, "bold"), width=24, height=2, bd=0, fg="white")

    tk.Button(frame, text="Age Detection", bg="#1f78ff", command=lambda: _safe_run(run_age_detection), **button_style).grid(row=0, column=0, padx=10, pady=8)
    tk.Button(frame, text="Emotion Detection (Text)", bg="#00a86b", command=lambda: _safe_run(run_emotion_text), **button_style).grid(row=1, column=0, padx=10, pady=8)
    tk.Button(frame, text="Emotion Detection (Emoji)", bg="#ff8c42", command=lambda: _safe_run(run_emotion_emoji), **button_style).grid(row=2, column=0, padx=10, pady=8)
    tk.Button(frame, text="Gesture Calculator", bg="#7b61ff", command=lambda: _safe_run(run_gesture_calculator), **button_style).grid(row=3, column=0, padx=10, pady=8)

    footer = tk.Label(
        root,
        text="Structured for portfolio, GitHub, and presentation use",
        font=("Helvetica", 9),
        bg="#f5f7fb",
        fg="#6c7891",
    )
    footer.pack(side="bottom", pady=16)

    root.mainloop()
