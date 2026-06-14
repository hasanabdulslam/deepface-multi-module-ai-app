import cv2
from deepface import DeepFace
import pkg_resources
import numpy as np

# تحميل مصنف الوجه باستخدام المسار الصحيح
haar_cascade_path = pkg_resources.resource_filename('cv2', 'data/haarcascade_frontalface_default.xml')
face_cascade = cv2.CascadeClassifier(haar_cascade_path)

# فتح الكاميرا
cap = cv2.VideoCapture(0)

# قائمة لتخزين التوقعات
age_predictions = []

while True:
    # التقاط إطار من الكاميرا
    ret, frame = cap.read()

    # إذا تم التقاط الإطار بنجاح
    if ret:
        try:
            # استخدام OpenCV للكشف عن الوجوه
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))

            for (x, y, w, h) in faces:
                # رسم إطار حول الوجه
                cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

                # استخراج الوجه من الإطار
                face = frame[y:y + h, x:x + w]

                # تحليل تعبيرات الوجه باستخدام DeepFace
                analysis = DeepFace.analyze(face, actions=['age'], enforce_detection=False)
                print("Analysis result:", analysis)  # طباعة نتيجة التحليل للتحقق

                # التأكد من أن التحليل ليس قائمة وأنه قاموس
                if isinstance(analysis, list) and len(analysis) > 0 and isinstance(analysis[0], dict):
                    # الحصول على العمر المتوقع
                    age = analysis[0].get('age', None)
                    print("Detected age:", age)  # طباعة العمر المكتشف للتحقق

                    if age is not None:
                        age_predictions.append(age)

                        # حساب المتوسط إذا كانت لدينا عدد كافي من التوقعات
                        if len(age_predictions) > 10:
                            avg_age = np.mean(age_predictions)
                            print("Average age:", avg_age)

                            # رسم مربع أسود فوق الوجه
                            cv2.rectangle(frame, (x, y - 30), (x + w, y), (0, 0, 0), -1)

                            # كتابة المتوسط داخل المربع الأسود
                            cv2.putText(frame, f'Age: {int(avg_age)}', (x + 5, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 255, 255), 2)
                    else:
                        print("No age found.")  # رسالة تصحيحية في حالة عدم وجود عمر
                else:
                    print("Analysis result is not a list of dictionaries.")  # رسالة تصحيحية إذا كان التحليل ليس قائمة من القواميس
        except Exception as e:
            print("Error:", e)

        # عرض الإطار
        cv2.imshow('Video', frame)

    # كسر الحلقة عند الضغط على المفتاح 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# تحرير الكاميرا وإغلاق النوافذ
cap.release()
cv2.destroyAllWindows()
