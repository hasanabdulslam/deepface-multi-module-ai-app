import cv2
from deepface import DeepFace
from PIL import Image, ImageDraw, ImageFont
import numpy as np
import os

# تحديد المسار الثابت للملف Haarcascade
haarcascade_path = 'haarcascade_frontalface_default.xml'
print(f"Haarcascade path: {haarcascade_path}")

# تحميل مصنف الوجه باستخدام المسار الصحيح
face_cascade = cv2.CascadeClassifier(haarcascade_path)

if face_cascade.empty():
    print("Error loading Haarcascade XML file.")
else:
    print("Haarcascade XML file loaded successfully.")

# دالة لتحليل تعبير الوجه واختيار الإيموجي المناسب
def get_emotion_emoji(face):
    try:
        # تحليل تعبير الوجه باستخدام DeepFace
        analysis = DeepFace.analyze(face, actions=['emotion'], enforce_detection=False)
        print(f"Analysis result: {analysis}")

        if isinstance(analysis, list):
            analysis = analysis[0]

        if 'dominant_emotion' in analysis:
            emotion = analysis['dominant_emotion']
        else:
            print("Error: 'dominant_emotion' not found in analysis result.")
            return '😶'
        
        # اختيار الإيموجي المناسب بناءً على التعبير
        if emotion == 'happy':
            emoji = '😊'
        elif emotion == 'sad':
            emoji = '😢'
        elif emotion == 'angry':
            emoji = '😠'
        elif emotion == 'surprise':
            emoji = '😲'
        elif emotion == 'neutral':
            emoji = '😐'
        else:
            emoji = '😶'
        
        return emoji
    except Exception as e:
        print(f"Error analyzing face: {e}")
        return '😶'  # إيموجي غير معروف في حالة حدوث خطأ

# دالة لإضافة الإيموجي باستخدام Pillow
def add_emoji_to_frame(frame, emoji, x, y):
    # تحويل إطار OpenCV إلى صورة PIL
    pil_image = Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
    draw = ImageDraw.Draw(pil_image)
    
    # تحميل الخط المناسب
    font_path = "/System/Library/Fonts/Apple Color Emoji.ttc"  # تأكد من المسار الصحيح للخط
    if not os.path.exists(font_path):
        print("Font file not found.")
        return frame
    
    try:
        font = ImageFont.truetype(font_path, 40)  # يمكنك تجربة قيم أخرى هنا
    except IOError:
        print("Font size is invalid.")
        return frame
    
    # رسم الإيموجي على الصورة
    draw.text((x, y), emoji, font=font, fill=(255, 255, 255))
    
    # تحويل الصورة PIL مرة أخرى إلى إطار OpenCV
    return cv2.cvtColor(np.array(pil_image), cv2.COLOR_RGB2BGR)

# فتح الكاميرا
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: Could not open video capture.")
else:
    print("Video capture opened successfully.")

while True:
    # التقاط إطار من الكاميرا
    ret, frame = cap.read()

    if not ret:
        print("Error: Failed to capture frame.")
        break

    # استخدام OpenCV للكشف عن الوجوه
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))

    for (x, y, w, h) in faces:
        # استخراج الوجه من الإطار
        face = frame[y:y + h, x:x + w]

        # الحصول على الإيموجي المناسب للحالة
        emoji = get_emotion_emoji(face)
        print(f"Emoji for face at ({x}, {y}, {w}, {h}): {emoji}")

        # رسم الإطار حول الوجه
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

        # كتابة الإيموجي فوق الإطار باستخدام Pillow
        frame = add_emoji_to_frame(frame, emoji, x, y - 40)

    # عرض الإطار
    cv2.imshow('Video', frame)

    # كسر الحلقة عند الضغط على المفتاح 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# تحرير الكاميرا وإغلاق النوافذ
cap.release()
cv2.destroyAllWindows()
