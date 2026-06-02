"""
Improved Tomato Disease Detection Model Training
This script retrains the model with data augmentation for better generalization
"""

import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers
from tensorflow.keras.preprocessing.image import ImageDataGenerator
import json
import os

# Configuration
IMG_SIZE = (128, 128)
BATCH_SIZE = 32
EPOCHS = 50
DATASET_PATH = './Dataset/train'

# ═══════════════════════════════════════════════════════════════════
# DATA AUGMENTATION - Makes model robust to real-world images
# ═══════════════════════════════════════════════════════════════════

# Training data augmentation - creates variations of training images
train_datagen = ImageDataGenerator(
    rescale=1./255,                    # Normalize to [0,1]
    rotation_range=40,                 # Randomly rotate images by 0-40 degrees
    width_shift_range=0.2,             # Randomly shift images horizontally
    height_shift_range=0.2,            # Randomly shift images vertically
    shear_range=0.2,                   # Shear transformation
    zoom_range=0.2,                    # Random zoom
    horizontal_flip=True,              # Randomly flip images horizontally
    vertical_flip=True,                # Randomly flip images vertically
    brightness_range=[0.7, 1.3],       # Random brightness adjustment
    fill_mode='nearest',               # Fill in missing pixels
    validation_split=0.2               # Use 20% for validation
)

# Validation data - only rescaling, no augmentation
val_datagen = ImageDataGenerator(
    rescale=1./255,
    validation_split=0.2
)

# Load training data
train_generator = train_datagen.flow_from_directory(
    DATASET_PATH,
    target_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    class_mode='categorical',
    subset='training',
    shuffle=True
)

# Load validation data
validation_generator = val_datagen.flow_from_directory(
    DATASET_PATH,
    target_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    class_mode='categorical',
    subset='validation',
    shuffle=False
)

# Get class names
class_names = list(train_generator.class_indices.keys())
num_classes = len(class_names)

print(f"\n{'='*60}")
print(f"Training Configuration:")
print(f"{'='*60}")
print(f"Number of classes: {num_classes}")
print(f"Classes: {class_names}")
print(f"Training samples: {train_generator.samples}")
print(f"Validation samples: {validation_generator.samples}")
print(f"Image size: {IMG_SIZE}")
print(f"Batch size: {BATCH_SIZE}")
print(f"Epochs: {EPOCHS}")
print(f"{'='*60}\n")

# ═══════════════════════════════════════════════════════════════════
# MODEL ARCHITECTURE - Improved with Dropout and Batch Normalization
# ═══════════════════════════════════════════════════════════════════

model = keras.Sequential([
    # Input layer
    layers.Input(shape=(IMG_SIZE[0], IMG_SIZE[1], 3)),
    
    # Block 1
    layers.Conv2D(32, (3, 3), activation='relu', padding='same'),
    layers.BatchNormalization(),
    layers.Conv2D(32, (3, 3), activation='relu', padding='same'),
    layers.BatchNormalization(),
    layers.MaxPooling2D((2, 2)),
    layers.Dropout(0.25),
    
    # Block 2
    layers.Conv2D(64, (3, 3), activation='relu', padding='same'),
    layers.BatchNormalization(),
    layers.Conv2D(64, (3, 3), activation='relu', padding='same'),
    layers.BatchNormalization(),
    layers.MaxPooling2D((2, 2)),
    layers.Dropout(0.25),
    
    # Block 3
    layers.Conv2D(128, (3, 3), activation='relu', padding='same'),
    layers.BatchNormalization(),
    layers.Conv2D(128, (3, 3), activation='relu', padding='same'),
    layers.BatchNormalization(),
    layers.MaxPooling2D((2, 2)),
    layers.Dropout(0.25),
    
    # Block 4
    layers.Conv2D(256, (3, 3), activation='relu', padding='same'),
    layers.BatchNormalization(),
    layers.Conv2D(256, (3, 3), activation='relu', padding='same'),
    layers.BatchNormalization(),
    layers.MaxPooling2D((2, 2)),
    layers.Dropout(0.25),
    
    # Dense layers
    layers.Flatten(),
    layers.Dense(512, activation='relu'),
    layers.BatchNormalization(),
    layers.Dropout(0.5),
    layers.Dense(256, activation='relu'),
    layers.BatchNormalization(),
    layers.Dropout(0.5),
    layers.Dense(num_classes, activation='softmax')
])

# Compile model
model.compile(
    optimizer=keras.optimizers.Adam(learning_rate=0.0001),
    loss='categorical_crossentropy',
    metrics=['accuracy']
)

model.summary()

# ═══════════════════════════════════════════════════════════════════
# CALLBACKS - Improve training
# ═══════════════════════════════════════════════════════════════════

callbacks = [
    # Save best model
    keras.callbacks.ModelCheckpoint(
        'best_tomato_model_improved.h5',
        monitor='val_accuracy',
        save_best_only=True,
        mode='max',
        verbose=1
    ),
    
    # Reduce learning rate when validation loss plateaus
    keras.callbacks.ReduceLROnPlateau(
        monitor='val_loss',
        factor=0.5,
        patience=5,
        min_lr=0.00001,
        verbose=1
    ),
    
    # Stop training if no improvement
    keras.callbacks.EarlyStopping(
        monitor='val_accuracy',
        patience=10,
        restore_best_weights=True,
        verbose=1
    )
]

# ═══════════════════════════════════════════════════════════════════
# TRAIN MODEL
# ═══════════════════════════════════════════════════════════════════

print("\n🚀 Starting training...\n")

history = model.fit(
    train_generator,
    validation_data=validation_generator,
    epochs=EPOCHS,
    callbacks=callbacks,
    verbose=1
)

# ═══════════════════════════════════════════════════════════════════
# SAVE MODEL AND METADATA
# ═══════════════════════════════════════════════════════════════════

# Save final model
model.save('best_tomato_model_improved.h5')
print("\n✅ Model saved as 'best_tomato_model_improved.h5'")

# Save metadata
metadata = {
    'class_names': class_names,
    'num_classes': num_classes,
    'img_size': list(IMG_SIZE),
    'training_samples': train_generator.samples,
    'validation_samples': validation_generator.samples,
    'final_train_accuracy': float(history.history['accuracy'][-1]),
    'final_val_accuracy': float(history.history['val_accuracy'][-1]),
    'epochs_trained': len(history.history['accuracy'])
}

with open('model_metadata_improved.json', 'w') as f:
    json.dump(metadata, f, indent=2)

print("✅ Metadata saved as 'model_metadata_improved.json'")

# ═══════════════════════════════════════════════════════════════════
# EVALUATION
# ═══════════════════════════════════════════════════════════════════

print("\n" + "="*60)
print("Training Complete!")
print("="*60)
print(f"Final Training Accuracy: {metadata['final_train_accuracy']*100:.2f}%")
print(f"Final Validation Accuracy: {metadata['final_val_accuracy']*100:.2f}%")
print(f"Epochs Trained: {metadata['epochs_trained']}")
print("="*60)

print("\n📊 To use the new model:")
print("1. Backup your current model: best_tomato_model.h5")
print("2. Replace it with: best_tomato_model_improved.h5")
print("3. Update model_metadata.json with model_metadata_improved.json")
print("4. Restart your backend server")
print("\n✨ The new model will accept tomato images from any source!")
