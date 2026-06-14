from __future__ import annotations
import cv2, time
from app.utils.resources import get_face_cascade
from app.utils.deepface_helpers import analyze_emotion
from app.utils.vision import draw_countdown

def run_emotion_text(camera_index: int = 0, countdown_seconds: int = 5):
    face_cascade = get_face_cascade()
    cap = cv2.VideoCapture(camera_index)
    if not cap.isOpened():
        raise RuntimeError("Could not open camera.")

    start_time = time.time()
    while True:
        ok, frame = cap.read()
        if not ok:
            break

        elapsed = time.time() - start_time
        if elapsed < countdown_seconds:
            frame = draw_countdown(frame, countdown_seconds - int(elapsed))
            cv2.imshow("Emotion Detection (Text) - Preview", frame)
        else:
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))
            for (x, y, w, h) in faces:
                face = frame[y:y+h, x:x+w]
                emotion = analyze_emotion(face)
                cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
                cv2.putText(frame, f"Emotion: {emotion}", (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 255, 255), 2)
            cv2.imshow("Emotion Detection (Text) - Result", frame)
            cv2.waitKey(5000)
            break

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()
