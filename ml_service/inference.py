import numpy as np
from tensorflow.keras.preprocessing import image

def predict_disease(model_path, img_path):
    # Load the field-hardened model
    model = tf.keras.models.load_model(model_path)
    
    # Preprocessing the farmer-uploaded image [cite: 9]
    img = image.load_img(img_path, target_size=(224, 224))
    x = image.img_to_array(img)
    x = np.expand_dims(x, axis=0)
    x = x / 255.0 # Normalization
    
    predictions = model.predict(x)
    confidence = np.max(predictions)
    
    # Threshold check: Mandated confidence target of over 85% [cite: 9, 48]
    if confidence < 0.85:
        return "Inconclusive - Expert Review Required", confidence
    
    classes = ['Maize Blight', 'Gray Leaf Spot', 'Rust', 'Healthy']
    return classes[np.argmax(predictions)], confidence