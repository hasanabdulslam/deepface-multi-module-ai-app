import cv2
from deepface import DeepFace
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error
import numpy as np
import pandas as pd

# دالة لاستخراج ميزات الوجه باستخدام DeepFace
def extract_features(image_path):
    try:
        print(f"Extracting features from {image_path}")
        features = DeepFace.represent(img_path=image_path, model_name='Facenet')
        # تحويل الميزات إلى numpy array
        features_array = np.array(features).flatten()
        print(f"Features for {image_path}: {features_array}")
        return features_array
    except Exception as e:
        print(f"Error extracting features from {image_path}: {e}")
        return None

# افتراض أن لدينا DataFrame يحتوي على الأعمدة 'image_path' و 'IQ'
# استبدل هذه البيانات بالبيانات الحقيقية
data = pd.DataFrame({
    'image_path': ['path_to_image1.jpg', 'path_to_image2.jpg', 'path_to_image3.jpg'],
    'IQ': [110, 125, 115]
})

# استخراج الميزات
print("Extracting features...")
data['features'] = data['image_path'].apply(extract_features)

# إزالة الصفوف التي لم نتمكن من استخراج الميزات منها
data = data.dropna(subset=['features'])

# تحقق من عدد العينات بعد استخراج الميزات
print(f"Number of samples after feature extraction: {len(data)}")

# فصل الميزات والهدف
X = np.array(data['features'].tolist())
y = data['IQ'].values

# تحقق من البيانات قبل تقسيمها
print(f"Features shape: {X.shape}, Labels shape: {y.shape}")

# تقسيم البيانات إلى مجموعات تدريب واختبار
if len(data) > 0:
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # تدريب النموذج
    model = LinearRegression()
    model.fit(X_train, y_train)

    # التنبؤ باستخدام النموذج
    y_pred = model.predict(X_test)

    # تقييم النموذج
    mse = mean_squared_error(y_test, y_pred)
    print(f'Mean Squared Error: {mse}')

    # دالة لتحديد نسبة الذكاء بناءً على صورة الوجه
    def predict_iq(image_path):
        features = extract_features(image_path)
        if features is not None:
            features = np.array(features).reshape(1, -1)  # التأكد من أن الميزات هي numpy array وبالأبعاد الصحيحة
            iq = model.predict(features)
            return iq[0]
        else:
            return "Could not extract features from the image."

    # اختبار النموذج مع صورة جديدة
    print(predict_iq('path_to_new_image.jpg'))
else:
    print("No data available for training. Please check the image paths and feature extraction process.")
