import tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator

# 1. Defining standard normalization for field-hardened images
def get_data_loaders(nyeri_data_dir, batch_size=32):
    # Augmentation to simulate varied field conditions (lighting, angles)
    train_datagen = ImageDataGenerator(
        rescale=1./255,
        rotation_range=20,
        width_shift_range=0.2,
        height_shift_range=0.2,
        horizontal_flip=True,
        validation_split=0.2 # Reserving 20% for validation
    )

    # Loading the 500 expert-annotated ground-truth images
    train_generator = train_datagen.flow_from_directory(
        nyeri_data_dir,
        target_size=(224, 224), # Standard ResNet50 input size [cite: 120]
        batch_size=batch_size,
        class_mode='categorical',
        subset='training'
    )
    
    return train_generator