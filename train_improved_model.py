"""
Improved Tomato Disease Detection Model Training
Optimized for accepting all tomato images and rejecting non-tomato plants
"""

import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers
from tensorflow.keras.preprocessing.image import ImageDataGenerator
import json
import os
import numpy as np
from datetime import datetime

print("="*70)
print("🍅 TOMATO DISEASE DETECTION - MODEL TRAINING")
print("="*70)
print(f"TensorFlow Version: {tf.__version__}")
print(f"Training Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print("="*70)

# Configuration
IMG_SIZE = (128, 128)
BATCH_SIZE = 32
EPOCHS = 50
TRAIN_PATH = './Dataset/train'
VAL_PATH = './Dataset/val'

# Check if dataset exists
if not os.path.exists(TRAIN_PATH):
    print(f"❌ ERROR: Training dataset not found at {TRAIN_PATH}")
    exit(1)

if not os.path.exists(VAL_PATH):
    print(f"❌ ERROR: Validation dataset not found at {VAL_PATH}")
    exit(1)

print(f"\n✅ Dataset found!")
print(f"   Training path: {TRAIN_PATH}")
print(f"   Validation path: {VAL_PATH}")

# ═══════════════════════════════════════════════════════════════════
# DATA AUGMENTATION - Makes model robust to real-world images
# ═══════════════════════════════════════════════════════════════════

print("\n📊 Setting up data augmentation...")

# AGGRESSIVE augmentation for training - creates many variations
train_datagen = ImageDataGenerator(
    rescale=1./255,                    # Normalize to [0,1]
    rotation_range=45,                 # Rotate 0-45 degrees (leaves can be at any angle)
    width_shift_range=0.25,            # Shift horizontally (leaf not centered)
    height_shift_range=0.25,           # Shift vertically
    shear_range=0.2,                   # Shear transformation
    zoom_range=0.3,                    # Zoom 70%-130% (close-up or far shots)
    horizontal_flip=True,              # Mirror image
    vertical_flip=True,                # Upside down
    brightness_range=[0.6, 1.4],       # Brightness 60%-140% (different lighting)
    channel_shift_range=20,            # Color variation (different cameras)
    fill_mode='nearest'                # Fill missing pixels
)

# Validation data - only rescaling, no augmentation
val_datagen = ImageDataGenerator(rescale=1./255)

# Load training data
print("\n📁 Loading training data...")
train_generator = train_datagen.flow_from_directory(
    TRAIN_PATH,
    target_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    class_mode='categorical',
    shuffle=True,
    seed=42
)

# Load validation data
print("📁 Loading validation data...")
validation_generator = val_datagen.flow_from_directory(
    VAL_PATH,
    target_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    class_mode='categorical',
    shuffle=False
)

# Get class names
class_names = list(train_generator.class_indices.keys())
num_classes = len(class_names)

print("\n" + "="*70)
print("📋 TRAINING CONFIGURATION")
print("="*70)
print(f"Number of classes: {num_classes}")
print(f"Classes:")
for i, name in enumerate(class_names):
    print(f"  {i}. {name}")
print(f"\nTraining samples: {train_generator.samples}")
print(f"Validation samples: {validation_generator.samples}")
print(f"Image size: {IMG_SIZE}")
print(f"Batch size: {BATCH_SIZE}")
print(f"Max epochs: {EPOCHS}")
print("="*70)

# ═══════════════════════════════════════════════════════════════════
# MODEL ARCHITECTURE - Deep CNN with Regularization
# ═══════════════════════════════════════════════════════════════════

print("\n🏗️  Building model architecture...")

model = keras.Sequential([
    # Input layer
    layers.Input(shape=(IMG_SIZE[0], IMG_SIZE[1], 3)),
    
    # Block 1 - Extract basic features
    layers.Conv2D(32, (3, 3), activation='relu', padding='same'),
    layers.BatchNormalization(),
    layers.Conv2D(32, (3, 3), activation='relu', padding='same'),
    layers.BatchNormalization(),
    layers.MaxPooling2D((2, 2)),
    layers.Dropout(0.25),
    
    # Block 2 - Extract more complex features
    layers.Conv2D(64, (3, 3), activation='relu', padding='same'),
    layers.BatchNormalization(),
    layers.Conv2D(64, (3, 3), activation='relu', padding='same'),
    layers.BatchNormalization(),
    layers.MaxPooling2D((2, 2)),
    layers.Dropout(0.25),
    
    # Block 3 - Extract high-level features
    layers.Conv2D(128, (3, 3), activation='relu', padding='same'),
    layers.BatchNormalization(),
    layers.Conv2D(128, (3, 3), activation='relu', padding='same'),
    layers.BatchNormalization(),
    layers.MaxPooling2D((2, 2)),
    layers.Dropout(0.3),
    
    # Block 4 - Extract very high-level features
    layers.Conv2D(256, (3, 3), activation='relu', padding='same'),
    layers.BatchNormalization(),
    layers.Conv2D(256, (3, 3), activation='relu', padding='same'),
    layers.BatchNormalization(),
    layers.MaxPooling2D((2, 2)),
    layers.Dropout(0.3),
    
    # Dense layers - Classification
    layers.Flatten(),
    layers.Dense(512, activation='relu'),
    layers.BatchNormalization(),
    layers.Dropout(0.5),
    layers.Dense(256, activation='relu'),
    layers.BatchNormalization(),
    layers.Dropout(0.5),
    
    # Output layer
    layers.Dense(num_classes, activation='softmax')
])

# Compile model with optimizer and loss function
model.compile(
    optimizer=keras.optimizers.Adam(learning_rate=0.0001),
    loss='categorical_crossentropy',
    metrics=['accuracy', keras.metrics.TopKCategoricalAccuracy(k=2, name='top_2_accuracy')]
)

print("\n📐 Model Architecture:")
model.summary()

# Calculate total parameters
total_params = model.count_params()
print(f"\n📊 Total parameters: {total_params:,}")

# ═══════════════════════════════════════════════════════════════════
# CALLBACKS - Improve training and save best model
# ═══════════════════════════════════════════════════════════════════

print("\n⚙️  Setting up training callbacks...")

callbacks = [
    # Save best model based on validation accuracy
    keras.callbacks.ModelCheckpoint(
        'best_tomato_model_NEW.h5',
        monitor='val_accuracy',
        save_best_only=True,
        mode='max',
        verbose=1,
        save_weights_only=False
    ),
    
    # Reduce learning rate when validation loss plateaus
    keras.callbacks.ReduceLROnPlateau(
        monitor='val_loss',
        factor=0.5,
        patience=5,
        min_lr=0.000001,
        verbose=1,
        mode='min'
    ),
    
    # Stop training if no improvement for 15 epochs
    keras.callbacks.EarlyStopping(
        monitor='val_accuracy',
        patience=15,
        restore_best_weights=True,
        verbose=1,
        mode='max'
    ),
    
    # Log training progress
    keras.callbacks.CSVLogger(
        'training_log.csv',
        separator=',',
        append=False
    )
]

# ═══════════════════════════════════════════════════════════════════
# TRAIN MODEL
# ═══════════════════════════════════════════════════════════════════

print("\n" + "="*70)
print("🚀 STARTING TRAINING")
print("="*70)
print("This will take 2-4 hours on CPU or 30-60 minutes on GPU")
print("You can monitor progress below...")
print("="*70 + "\n")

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

print("\n" + "="*70)
print("💾 SAVING MODEL AND METADATA")
print("="*70)

# Save final model (in case it's better than checkpointed one)
model.save('best_tomato_model_FINAL.h5')
print("✅ Final model saved as 'best_tomato_model_FINAL.h5'")

# Determine which model to use (checkpoint or final)
best_val_acc = max(history.history['val_accuracy'])
final_val_acc = history.history['val_accuracy'][-1]

if final_val_acc >= best_val_acc:
    print("✅ Using final model (best performance)")
    best_model_path = 'best_tomato_model_FINAL.h5'
else:
    print("✅ Using checkpointed model (best performance)")
    best_model_path = 'best_tomato_model_NEW.h5'

# Create comprehensive metadata
metadata = {
    'class_names': class_names,
    'num_classes': num_classes,
    'img_size': list(IMG_SIZE),
    'training_samples': train_generator.samples,
    'validation_samples': validation_generator.samples,
    'batch_size': BATCH_SIZE,
    'epochs_trained': len(history.history['accuracy']),
    'final_train_accuracy': float(history.history['accuracy'][-1]),
    'final_val_accuracy': float(history.history['val_accuracy'][-1]),
    'best_val_accuracy': float(best_val_acc),
    'final_train_loss': float(history.history['loss'][-1]),
    'final_val_loss': float(history.history['val_loss'][-1]),
    'training_date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
    'model_file': best_model_path,
    'augmentation_applied': True,
    'disease_info': {
        'Tomato___Bacterial_spot': {
            'description': 'Bacterial spot caused by Xanthomonas bacteria. Brown spots with yellow halos on leaves.',
            'treatment': 'Apply copper-based bactericides. Remove infected leaves. Avoid overhead irrigation.',
            'prevention': 'Use certified disease-free seeds. Rotate crops annually.',
            'description_rw': 'Iterwa na bagiteri ya Xanthomonas. Amabara yijimye afite inkombe z\'umuhondo ku mababi.',
            'treatment_rw': 'Koresha imiti yica bagiteri ikoze mu muringa. Kuraho amababi arwaye. Irinde kuhira ubishushanya hejuru y\'amababi.',
            'prevention_rw': 'Koresha imbuto zizewe zitagira indwara. Hinduranya ibihingwa buri mwaka.'
        },
        'Tomato___Early_blight': {
            'description': 'Early blight caused by Alternaria solani fungus. Dark concentric rings on lower leaves.',
            'treatment': 'Apply fungicides (chlorothalonil or mancozeb). Remove infected foliage.',
            'prevention': 'Mulch soil. Ensure proper plant spacing for air circulation.',
            'description_rw': 'Iterwa n\'agahumyo ka Alternaria solani. Amabara yijimye y\'umuzenguruko ku mababi yo hasi.',
            'treatment_rw': 'Koresha imiti yica uduhumyo (chlorothalonil cyangwa mancozeb). Kuraho amababi yarwaye.',
            'prevention_rw': 'Sasa isaso mu murima. Tanga umwanya uhagije hagati y\'ibihingwa kugira ngo umwuka utambuke neza.'
        },
        'Tomato___Late_blight': {
            'description': 'Late blight caused by Phytophthora infestans. Water-soaked lesions, white mold on leaves.',
            'treatment': 'Apply systemic fungicides immediately. Remove all infected plant parts.',
            'prevention': 'Plant resistant varieties. Avoid wet foliage. Improve drainage.',
            'description_rw': 'Iterwa na Phytophthora infestans. Indwara igaragaza amabara yijimye, uruhumbu rwera ku mababi.',
            'treatment_rw': 'Koresha imiti yica uduhumyo mu maguru mashya. Kuraho ibice byose by\'igihingwa byarwaye.',
            'prevention_rw': 'Hinga imbuto zihanganira indwara. Irinde ko amababi atoha. Kora uburyo bwiza bwo kuyobora amazi.'
        },
        'Tomato___Leaf_Mold': {
            'description': 'Leaf mold caused by Fulvia fulva. Yellow patches on upper leaf, olive mold below.',
            'treatment': 'Improve ventilation. Apply fungicides. Remove heavily infected leaves.',
            'prevention': 'Maintain low humidity. Space plants adequately.',
            'description_rw': 'Iterwa n\'agahumyo ka Fulvia fulva. Amabara y\'umuhondo hejuru y\'ikibabi, uruhumbu hasi yacyo.',
            'treatment_rw': 'Ongera uburyo umwuka utambuka. Koresha imiti yica uduhumyo. Kuraho amababi yarwaye cyane.',
            'prevention_rw': 'Irinde ububobere bwinshi. Tanga umwanya uhagije hagati y\'ibihingwa.'
        },
        'Tomato___Septoria_leaf_spot': {
            'description': 'Septoria leaf spot caused by Septoria lycopersici. Small circular spots with dark borders.',
            'treatment': 'Remove infected leaves. Apply copper fungicides or chlorothalonil.',
            'prevention': 'Avoid working with wet plants. Stake plants to improve airflow.',
            'description_rw': 'Iterwa n\'agahumyo ka Septoria lycopersici. Utubara duto tw\'uruziga dufite inkombe zijimye.',
            'treatment_rw': 'Kuraho amababi yarwaye. Koresha imiti yica uduhumyo cyangwa chlorothalonil.',
            'prevention_rw': 'Irinde gukora mu bihingwa bitose. Koresha imambo kugira ngo umwuka utambuke neza.'
        },
        'Tomato___healthy': {
            'description': 'No disease detected. Your tomato plant appears healthy!',
            'treatment': 'No treatment needed.',
            'prevention': 'Continue good agricultural practices. Monitor regularly.',
            'description_rw': 'Nta ndwara yagaragaye. Igihingwa cyawe cy\'inyanya kimeze neza!',
            'treatment_rw': 'Nta muti ukenewe.',
            'prevention_rw': 'Komeza ibikorwa byiza by\'ubuhinzi. Bigenzure kenshi.'
        }
    }
}

# Save metadata
with open('model_metadata_NEW.json', 'w') as f:
    json.dump(metadata, f, indent=2)

print("✅ Metadata saved as 'model_metadata_NEW.json'")

# ═══════════════════════════════════════════════════════════════════
# EVALUATION AND SUMMARY
# ═══════════════════════════════════════════════════════════════════

print("\n" + "="*70)
print("📊 TRAINING COMPLETE - RESULTS SUMMARY")
print("="*70)
print(f"Training Duration: {len(history.history['accuracy'])} epochs")
print(f"\n📈 Final Metrics:")
print(f"   Training Accuracy:   {metadata['final_train_accuracy']*100:.2f}%")
print(f"   Validation Accuracy: {metadata['final_val_accuracy']*100:.2f}%")
print(f"   Best Val Accuracy:   {metadata['best_val_accuracy']*100:.2f}%")
print(f"   Training Loss:       {metadata['final_train_loss']:.4f}")
print(f"   Validation Loss:     {metadata['final_val_loss']:.4f}")

# Calculate overfitting indicator
overfit_gap = (metadata['final_train_accuracy'] - metadata['final_val_accuracy']) * 100
print(f"\n🎯 Overfitting Gap: {overfit_gap:.2f}%", end="")
if overfit_gap < 5:
    print(" ✅ Excellent!")
elif overfit_gap < 10:
    print(" ✅ Good!")
elif overfit_gap < 15:
    print(" ⚠️  Acceptable")
else:
    print(" ❌ High (model may be overfitting)")

print("\n📁 Generated Files:")
print(f"   1. {best_model_path} - Best trained model")
print(f"   2. model_metadata_NEW.json - Model configuration")
print(f"   3. training_log.csv - Training history")

print("\n" + "="*70)
print("🎉 NEXT STEPS")
print("="*70)
print("1. Backup your current model:")
print("   copy best_tomato_model.h5 best_tomato_model_OLD.h5")
print("   copy model_metadata.json model_metadata_OLD.json")
print("\n2. Replace with new model:")
print(f"   copy {best_model_path} best_tomato_model.h5")
print("   copy model_metadata_NEW.json model_metadata.json")
print("\n3. Restart your backend:")
print("   python backend_app.py")
print("\n4. Test with downloaded tomato images!")
print("="*70)

print(f"\n✨ Training completed at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print("🍅 Your model is now ready to accept all tomato images!")
