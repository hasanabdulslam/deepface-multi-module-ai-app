import cv2
from deepface import DeepFace
import pkg_resources
import numpy as np
import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageDraw, ImageFont, ImageTk
import os
import time
from cvzone.HandTrackingModule import HandDetector

# Load the pre-trained face detection model
cascade_path = '/Users/hassanabdulsalam/Desktop/Cihan Projects/deepface-master/haarcascade_frontalface_default.xml'
face_cascade = cv2.CascadeClassifier(cascade_path)

if face_cascade.empty():
    raise IOError(f"Could not load face cascade from {cascade_path}")

# تعريف كلاس Button
class Button:
    def __init__(self, pos, width, height, value):
        self.pos = pos
        self.width = width
        self.height = height
        self.value = value

    def draw(self, img):
        cv2.rectangle(img, self.pos, (self.pos[0] + self.width, self.pos[1] + self.height),
                      (225, 225, 225), cv2.FILLED)
        cv2.rectangle(img, self.pos, (self.pos[0] + self.width, self.pos[1] + self.height),
                      (50, 50, 50), 3)
        cv2.putText(img, self.value, (self.pos[0] + 30, self.pos[1] + 70), cv2.FONT_HERSHEY_PLAIN,
                    2, (50, 50, 50), 2)

    def checkClick(self, x, y, img):
        if self.pos[0] < x < self.pos[0] + self.width and \
                self.pos[1] < y < self.pos[1] + self.height:
            cv2.rectangle(img, (self.pos[0] + 3, self.pos[1] + 3),
                          (self.pos[0] + self.width - 3, self.pos[1] + self.height - 3),
                          (255, 255, 255), cv2.FILLED)
            cv2.putText(img, self.value, (self.pos[0] + 25, self.pos[1] + 80), cv2.FONT_HERSHEY_PLAIN,
                        5, (0, 0, 0), 5)
            return True
        else:
            return False

# دالة لتحليل تعبير الوجه واختيار الإيموجي المناسب
def get_emotion_emoji(face):
    try:
        analysis = DeepFace.analyze(face, actions=['emotion'], enforce_detection=False)
        if isinstance(analysis, list):
            analysis = analysis[0]
        emotion = analysis.get('dominant_emotion', 'neutral')
        emoji_map = {
            'happy': '😊',
            'sad': '😢',
            'angry': '😠',
            'surprise': '😲',
            'neutral': '😐'
        }
        return emoji_map.get(emotion, '😶')
    except Exception as e:
        print(f"Error analyzing face: {e}")
        return '😶'

# دالة لتحليل عمر الوجه
def get_age(face):
    try:
        analysis = DeepFace.analyze(face, actions=['age'], enforce_detection=False)
        if isinstance(analysis, list):
            analysis = analysis[0]
        age = analysis.get('age', "Unknown")
        return age
    except Exception as e:
        print(f"Error analyzing age: {e}")
        return "Unknown"

# دالة لتحليل تعبير الوجه مع الكتابة
def get_emotion_text(face):
    try:
        analysis = DeepFace.analyze(face, actions=['emotion'], enforce_detection=False)
        if isinstance(analysis, list):
            analysis = analysis[0]
        emotion = analysis.get('dominant_emotion', 'neutral')
        return emotion
    except Exception as e:
        print(f"Error analyzing face: {e}")
        return 'Unknown'

# دالة لإضافة الإيموجي باستخدام Pillow
def add_emoji_to_frame(frame, emoji, x, y):
    pil_image = Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
    draw = ImageDraw.Draw(pil_image)
    font_path = "/System/Library/Fonts/Apple Color Emoji.ttc"
    if not os.path.exists(font_path):
        print("Font file not found.")
        return frame
    try:
        font = ImageFont.truetype(font_path, 40)
    except IOError:
        print("Font size is invalid.")
        return frame
    draw.text((x, y), emoji, font=font, fill=(255, 255, 255))
    return cv2.cvtColor(np.array(pil_image), cv2.COLOR_RGB2BGR)

# دالة لعرض المؤقت والرسالة على الفيديو
def show_countdown(frame, countdown):
    cv2.putText(frame, f'Get ready! {countdown}s', (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2, cv2.LINE_AA)
    return frame

# دالة لفتح الكاميرا وعرض التعابير مع الإيموجي
def show_emotions_with_emoji():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        messagebox.showerror("Error", "Could not open video capture.")
        return
    
    start_time = time.time()
    countdown = 5
    while True:
        ret, frame = cap.read()
        if not ret:
            messagebox.showerror("Error", "Failed to capture frame.")
            break
        
        elapsed_time = time.time() - start_time
        if elapsed_time < 5:  # العد التنازلي
            frame = show_countdown(frame, countdown - int(elapsed_time))
        else:  # بعد انتهاء العد التنازلي
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))
            for (x, y, w, h) in faces:
                face = frame[y:y + h, x:x + w]
                emoji = get_emotion_emoji(face)
                cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
                frame = add_emoji_to_frame(frame, emoji, x, y - 40)
            cv2.imshow('Result', frame)
            cv2.waitKey(5000)  # عرض النتيجة لمدة 5 ثواني
            break
        
        cv2.imshow('Video', frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

# دالة لفتح الكاميرا وتحديد العمر
def show_age():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        messagebox.showerror("Error", "Could not open video capture.")
        return
    
    start_time = time.time()
    countdown = 5
    while True:
        ret, frame = cap.read()
        if not ret:
            messagebox.showerror("Error", "Failed to capture frame.")
            break
        
        elapsed_time = time.time() - start_time
        if elapsed_time < 5:  # العد التنازلي
            frame = show_countdown(frame, countdown - int(elapsed_time))
        else:  # بعد انتهاء العد التنازلي
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))
            for (x, y, w, h) in faces:
                face = frame[y:y + h, x:x + w]
                age = get_age(face)
                cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
                cv2.putText(frame, f'Age: {age}', (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
            cv2.imshow('Result', frame)
            cv2.waitKey(5000)  # عرض النتيجة لمدة 5 ثواني
            break
        
        cv2.imshow('Video', frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

# دالة لفتح الكاميرا وعرض التعابير مع الكتابة
def show_emotions_with_text():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        messagebox.showerror("Error", "Could not open video capture.")
        return
    
    start_time = time.time()
    countdown = 5
    while True:
        ret, frame = cap.read()
        if not ret:
            messagebox.showerror("Error", "Failed to capture frame.")
            break
        
        elapsed_time = time.time() - start_time
        if elapsed_time < 5:  # العد التنازلي
            frame = show_countdown(frame, countdown - int(elapsed_time))
        else:  # بعد انتهاء العد التنازلي
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))
            for (x, y, w, h) in faces:
                face = frame[y:y + h, x:x + w]
                emotion = get_emotion_text(face)
                cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
                cv2.putText(frame, f'Emotion: {emotion}', (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
            cv2.imshow('Result', frame)
            cv2.waitKey(5000)  # عرض النتيجة لمدة 5 ثواني
            break
        
        cv2.imshow('Video', frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

# دالة لتشغيل واجهة برنامج الآلة الحاسبة
def run_calculator():
    # تعريف الأزرار
    buttonListValues = [['7', '8', '9', '*'],
                        ['4', '5', '6', '-'],
                        ['1', '2', '3', '+'],
                        ['0', '/', '.', '='],
                        ['C', 'Q']]  # إضافة C للتفريغ و Q للخروج

    buttonList = []
    for y in range(4):  # 4 صفوف من الأزرار العادية
        for x in range(4):  # 4 أعمدة من الأزرار العادية
            xpos = x * 100 + 800
            ypos = y * 100 + 150
            buttonList.append(Button((xpos, ypos), 100, 100, buttonListValues[y][x]))

    # إضافة أزرار C و Q التي تحتل عمودين لكل منهما
    buttonList.append(Button((800, 550), 200, 100, 'C'))  # زر C
    buttonList.append(Button((1000, 550), 200, 100, 'Q'))  # زر Q

    # متغيرات
    myEquation = ''
    delayCounter = 0
    # كاميرا الويب
    cap = cv2.VideoCapture(0)
    detector = HandDetector(detectionCon=0.8, maxHands=1)

    while True:
        # الحصول على إطار الصورة
        success, img = cap.read()
        if not success or img is None:
            print("Failed to capture image from camera.")
            break
        
        img = cv2.flip(img, 1)
        hands, img = detector.findHands(img)

        # رسم كل الأزرار
        cv2.rectangle(img, (800, 70), (800 + 400, 70 + 100),
                      (225, 225, 225), cv2.FILLED)

        cv2.rectangle(img, (800, 70), (800 + 400, 70 + 100),
                      (50, 50, 50), 3)
        for button in buttonList:
            button.draw(img)

        # التحقق من وجود اليد
        if hands:
            # إيجاد المسافة بين الأصابع
            lmList = hands[0]['lmList']
            if len(lmList) > 12:  # التأكد من وجود عدد كافٍ من العلامات المرجعية
                length, _, img = detector.findDistance(lmList[8][:2], lmList[12][:2], img)
                x, y = lmList[8][:2]

                # إذا تم النقر التحقق من أي زر وتنفيذ العملية
                if length < 50 and delayCounter == 0:
                    for i, button in enumerate(buttonList):
                        if button.checkClick(x, y, img):
                            myValue = button.value  # الحصول على قيمة الزر مباشرة
                            if myValue == 'C':  # تفريغ المعادلة
                                myEquation = ''
                            elif myValue == 'Q':  # إنهاء البرنامج
                                cap.release()
                                cv2.destroyAllWindows()
                                return  # الخروج من الدالة للعودة إلى واجهة Tkinter
                            elif myValue == '=':
                                try:
                                    myEquation = str(eval(myEquation))
                                except:
                                    myEquation = 'Error'
                            else:
                                myEquation += myValue
                            delayCounter = 1

        # لتجنب النقرات المتعددة
        if delayCounter != 0:
            delayCounter += 1
            if delayCounter > 10:
                delayCounter = 0

        # التأكد من أن myEquation هو نص
        if not isinstance(myEquation, str):
            myEquation = str(myEquation)

        # التأكد من أن img ليست None قبل محاولة الكتابة عليها أو عرضها
        if img is not None:
            # كتابة المعادلة على الصورة
            cv2.putText(img, myEquation, (810, 130), cv2.FONT_HERSHEY_PLAIN, 3, (0, 0, 0), 3)

            # العرض
            cv2.imshow("Image", img)
        else:
            print("Error: Image frame is None. Cannot display or write text.")

        key = cv2.waitKey(1)
        if key == ord('c'):  # تفريغ المعادلة إذا تم الضغط على 'c'
            myEquation = ''
        elif key == ord('q'):  # إنهاء البرنامج إذا تم الضغط على 'q'
            break

    cap.release()
    cv2.destroyAllWindows()

# إنشاء واجهة المستخدم باستخدام Tkinter
root = tk.Tk()
root.title("Dashboard")

# تحميل الخلفية
background_image_path = '11.png'  # تأكد من وجود الصورة في نفس مسار البرنامج
bg_image = Image.open(background_image_path)
bg_photo = ImageTk.PhotoImage(bg_image)

# إعداد لوحة القماشية لعرض الخلفية
canvas = tk.Canvas(root, width=bg_image.width, height=bg_image.height)
canvas.pack(fill='both', expand=True)
canvas.create_image(0, 0, image=bg_photo, anchor='nw')

# دالة لإنشاء زر جميل
def create_button(text, command, x, y):
    button = tk.Button(root, text=text, command=command, font=('Helvetica', 12, 'bold'), bg='#ffffff', fg='black', activebackground='#005f99', activeforeground='black', relief='raised', bd=5, width=20)
    canvas.create_window(x, y, window=button)

# إضافة الأزرار إلى الواجهة
create_button("Emotions with Emoji", show_emotions_with_emoji, bg_image.width//2, bg_image.height//2 - 100)
create_button("Age Detection", show_age, bg_image.width//2, bg_image.height//2 - 50)
create_button("Emotions with Text", show_emotions_with_text, bg_image.width//2, bg_image.height//2)
create_button("Calculator", run_calculator, bg_image.width//2, bg_image.height//2 + 50)

# إضافة النص في أسفل اليسار
label = tk.Label(root, text="Designed by: Hasan Abdulslam Mohammed", font=('Helvetica', 10), bg='#ffffff', fg='black')
canvas.create_window(10, bg_image.height - 10, anchor='sw', window=label)

# تشغيل التطبيق
root.mainloop()
