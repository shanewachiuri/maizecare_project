import tensorflow as tf
from tensorflow.keras.applications import ResNet50
from tensorflow.keras.layers import Dense, GlobalAveragePooling2D, Dropout
from tensorflow.keras.models import Model

class MaizeCareAI:
    def __init__(self, num_classes=4): # Blight, GLS, Rust, Healthy [cite: 18]
        self.num_classes = num_classes
        self.base_model = ResNet50(weights='imagenet', include_top=False, input_shape=(224, 224, 3))
    
    def build_phase_one(self):
        """Phase 1: General Feature Extraction on PlantVillage Dataset"""
        # Freezing the base model to preserve ImageNet/PlantVillage features
        self.base_model.trainable = False 
        
        x = self.base_model.output
        x = GlobalAveragePooling2D()(x)
        x = Dense(512, activation='relu')(x)
        x = Dropout(0.3)(x) # Preventing overfitting on initial training
        predictions = Dense(self.num_classes, activation='softmax')(x)
        
        self.model = Model(inputs=self.base_model.input, outputs=predictions)
        self.model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])
        return self.model

    def build_phase_two(self):
        """Phase 2: Fine-tuning on 500 Nyeri Ground-Truth Images"""
        # Unfreezing the high-level layers to adapt to Nyeri specific domain
        self.base_model.trainable = True
        
        # We only fine-tune from layer 140 onwards to avoid destroying base features
        for layer in self.base_model.layers[:140]:
            layer.trainable = False
            
        # Using a much lower learning rate for fine-tuning to mitigate catastrophic forgetting
        optimizer = tf.keras.optimizers.Adam(learning_rate=1e-5)
        self.model.compile(optimizer=optimizer, loss='categorical_crossentropy', metrics=['accuracy'])
        return self.model

# Instantiate the AI Core
maize_ai = MaizeCareAI()
model = maize_ai.build_phase_one()