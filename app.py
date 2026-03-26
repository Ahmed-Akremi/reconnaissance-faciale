#!/usr/bin/env python3
"""
Facial Expression Recognition Chatbot
Stress Detection System for Facial Expressions
"""

import os
import sys
import numpy as np
import cv2
from pathlib import Path
import matplotlib.pyplot as plt
import seaborn as sns
from PIL import Image
import pickle
import json
from datetime import datetime
import warnings
from collections import Counter

warnings.filterwarnings('ignore')

# Import sklearn
try:
    from sklearn.metrics import (
        classification_report, confusion_matrix, accuracy_score,
        precision_recall_fscore_support
    )
except ImportError:
    print("ERROR: scikit-learn not installed. Install with: pip install scikit-learn")
    sys.exit(1)

# Try to import TensorFlow
try:
    import tensorflow as tf
    from tensorflow import keras
    from tensorflow.keras.models import Sequential, load_model
    from tensorflow.keras.layers import Conv2D, MaxPooling2D, Dense, Flatten, Dropout, BatchNormalization
    from tensorflow.keras.optimizers import Adam
    from tensorflow.keras.preprocessing.image import ImageDataGenerator
    from tensorflow.keras.callbacks import EarlyStopping, ReduceLROnPlateau
    TENSORFLOW_AVAILABLE = True
except ImportError:
    print("⚠️  TensorFlow not installed. Installing now...")
    os.system("pip install tensorflow")
    try:
        import tensorflow as tf
        from tensorflow import keras
        from tensorflow.keras.models import Sequential, load_model
        from tensorflow.keras.layers import Conv2D, MaxPooling2D, Dense, Flatten, Dropout, BatchNormalization
        from tensorflow.keras.optimizers import Adam
        from tensorflow.keras.preprocessing.image import ImageDataGenerator
        from tensorflow.keras.callbacks import EarlyStopping, ReduceLROnPlateau
        TENSORFLOW_AVAILABLE = True
    except:
        print("ERROR: Could not install TensorFlow")
        sys.exit(1)

# Constants
IMG_SIZE = 48
BATCH_SIZE = 32
EPOCHS = 15  # Reduced for faster training
EMOTIONS = ['angry', 'disgust', 'fear', 'happy', 'neutral', 'sad', 'surprise']
MODEL_PATH = 'emotion_model.h5'
HISTORY_PATH = 'training_history.pkl'
METADATA_PATH = 'model_metadata.json'


class FacialExpressionChatbot:
    """Facial Expression Recognition System"""
    
    def __init__(self):
        self.model = None
        self.history = None
        self.emotions = EMOTIONS
        self.metadata = {
            'created': datetime.now().isoformat(),
            'model_type': 'CNN',
            'img_size': IMG_SIZE,
            'emotions': EMOTIONS
        }
    
    def load_images_from_folder(self, folder_path, verbose=True):
        """Load images from folder with emotion labels."""
        images = []
        labels = []
        image_count = Counter()
        
        if not os.path.exists(folder_path):
            print(f"❌ Error: Folder not found: {folder_path}")
            return np.array([]), np.array([])
        
        for emotion_idx, emotion in enumerate(self.emotions):
            emotion_folder = os.path.join(folder_path, emotion)
            if not os.path.exists(emotion_folder):
                print(f"⚠️  Warning: Folder not found: {emotion_folder}")
                continue
            
            image_files = [f for f in os.listdir(emotion_folder) 
                          if f.lower().endswith(('.png', '.jpg', '.jpeg'))]
            
            if verbose:
                print(f"  Loading {emotion}... ({len(image_files)} images)")
            
            for filename in image_files:
                try:
                    img_path = os.path.join(emotion_folder, filename)
                    img = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)
                    
                    if img is not None:
                        img = cv2.resize(img, (IMG_SIZE, IMG_SIZE))
                        img = img / 255.0
                        images.append(img)
                        labels.append(emotion_idx)
                        image_count[emotion] += 1
                except Exception as e:
                    print(f"    ⚠️  Error loading {filename}: {str(e)[:50]}")
        
        if verbose and image_count:
            print(f"\n📊 Loaded images:")
            for emotion, count in image_count.items():
                print(f"  {emotion}: {count} images")
        
        return np.array(images), np.array(labels)
    
    def prepare_data(self, train_folder, test_folder):
        """Load and prepare training and test data."""
        print("\n" + "="*50)
        print("📁 Loading Dataset")
        print("="*50)
        
        print("\n📚 Training Data:")
        train_images, train_labels = self.load_images_from_folder(train_folder)
        
        print("\n🧪 Test Data:")
        test_images, test_labels = self.load_images_from_folder(test_folder)
        
        if len(train_images) == 0 or len(test_images) == 0:
            print("\n❌ Error: Could not load images. Check folder structure.")
            return None, None, None, None
        
        # Add channel dimension for CNN
        train_images = train_images.reshape(-1, IMG_SIZE, IMG_SIZE, 1)
        test_images = test_images.reshape(-1, IMG_SIZE, IMG_SIZE, 1)
        
        print(f"\n✅ Train data shape: {train_images.shape}")
        print(f"✅ Test data shape: {test_images.shape}")
        
        return train_images, train_labels, test_images, test_labels
    
    def build_model(self):
        """Build optimized CNN model for emotion classification."""
        model = Sequential([
            # Block 1
            Conv2D(32, (3, 3), activation='relu', padding='same', 
                   input_shape=(IMG_SIZE, IMG_SIZE, 1)),
            BatchNormalization(),
            Conv2D(64, (3, 3), activation='relu', padding='same'),
            BatchNormalization(),
            MaxPooling2D((2, 2)),
            Dropout(0.25),
            
            # Block 2
            Conv2D(64, (3, 3), activation='relu', padding='same'),
            BatchNormalization(),
            Conv2D(128, (3, 3), activation='relu', padding='same'),
            BatchNormalization(),
            MaxPooling2D((2, 2)),
            Dropout(0.25),
            
            # Block 3
            Conv2D(128, (3, 3), activation='relu', padding='same'),
            BatchNormalization(),
            Conv2D(256, (3, 3), activation='relu', padding='same'),
            BatchNormalization(),
            MaxPooling2D((2, 2)),
            Dropout(0.25),
            
            # Global Average Pooling and Dense
            Flatten(),
            Dense(256, activation='relu'),
            BatchNormalization(),
            Dropout(0.5),
            Dense(128, activation='relu'),
            BatchNormalization(),
            Dropout(0.5),
            Dense(len(self.emotions), activation='softmax')
        ])
        
        optimizer = Adam(learning_rate=0.001)
        model.compile(
            optimizer=optimizer,
            loss='sparse_categorical_crossentropy',
            metrics=['accuracy']
        )
        
        return model
    
    def train(self, train_images, train_labels, test_images, test_labels):
        """Train the model with optimizations."""
        print("\n" + "="*50)
        print("🏗️  Building Model")
        print("="*50)
        self.model = self.build_model()
        print(f"✅ Model built successfully")
        print(f"   Total parameters: {self.model.count_params():,}")
        
        # Data augmentation
        datagen = ImageDataGenerator(
            rotation_range=15,
            width_shift_range=0.1,
            height_shift_range=0.1,
            shear_range=0.15,
            zoom_range=0.15,
            horizontal_flip=True,
            fill_mode='nearest'
        )
        
        # Callbacks
        early_stop = EarlyStopping(
            monitor='val_loss',
            patience=3,
            restore_best_weights=True
        )
        reduce_lr = ReduceLROnPlateau(
            monitor='val_loss',
            factor=0.5,
            patience=2,
            min_lr=1e-7
        )
        
        print("\n" + "="*50)
        print("🎓 Training Model")
        print("="*50)
        
        self.history = self.model.fit(
            datagen.flow(train_images, train_labels, batch_size=BATCH_SIZE),
            epochs=EPOCHS,
            validation_data=(test_images, test_labels),
            callbacks=[early_stop, reduce_lr],
            verbose=1
        )
        
        # Save model and metadata
        self.model.save(MODEL_PATH)
        with open(HISTORY_PATH, 'wb') as f:
            pickle.dump(self.history.history, f)
        
        self.metadata['training_completed'] = datetime.now().isoformat()
        self.metadata['final_accuracy'] = float(self.history.history['accuracy'][-1])
        self.metadata['final_val_accuracy'] = float(self.history.history['val_accuracy'][-1])
        
        with open(METADATA_PATH, 'w') as f:
            json.dump(self.metadata, f, indent=2)
        
        print(f"\n✅ Model saved to {MODEL_PATH}")
        print(f"✅ History saved to {HISTORY_PATH}")
        print(f"✅ Metadata saved to {METADATA_PATH}")
    
    def evaluate(self, test_images, test_labels):
        """Evaluate model on test data with detailed metrics."""
        if self.model is None:
            self.load_model()
        
        if self.model is None:
            print("❌ Error: Model not loaded")
            return
        
        print("\n" + "="*50)
        print("📊 Evaluating Model")
        print("="*50)
        
        predictions = self.model.predict(test_images, verbose=0)
        pred_labels = np.argmax(predictions, axis=1)
        
        accuracy = accuracy_score(test_labels, pred_labels)
        print(f"\n✅ Test Accuracy: {accuracy:.4f} ({accuracy*100:.2f}%)")
        
        print("\n📋 Classification Report:")
        print(classification_report(test_labels, pred_labels, 
                                   target_names=self.emotions,
                                   digits=4))
        
        # Precision, Recall, F1
        precision, recall, f1, _ = precision_recall_fscore_support(
            test_labels, pred_labels, average='weighted'
        )
        print(f"📈 Weighted Metrics:")
        print(f"  Precision: {precision:.4f}")
        print(f"  Recall: {recall:.4f}")
        print(f"  F1-Score: {f1:.4f}")
        
        # Confusion Matrix
        cm = confusion_matrix(test_labels, pred_labels)
        self.plot_confusion_matrix(cm)
        
        return accuracy
    
    def plot_confusion_matrix(self, cm):
        """Plot and save confusion matrix."""
        plt.figure(figsize=(10, 8))
        sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', 
                    xticklabels=self.emotions, 
                    yticklabels=self.emotions,
                    cbar_kws={'label': 'Count'})
        plt.ylabel('Actual Label', fontsize=12)
        plt.xlabel('Predicted Label', fontsize=12)
        plt.title('Confusion Matrix - Emotion Classification', fontsize=14, fontweight='bold')
        plt.tight_layout()
        plt.savefig('confusion_matrix.png', dpi=300, bbox_inches='tight')
        print("✅ Confusion matrix saved as 'confusion_matrix.png'")
        plt.close()
    
    def plot_training_history(self):
        """Plot and save training history."""
        if self.history is None:
            try:
                with open(HISTORY_PATH, 'rb') as f:
                    self.history = type('obj', (object,), pickle.load(f))()
            except:
                print("❌ No training history available")
                return
        
        fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(14, 10))
        
        # Accuracy
        ax1.plot(self.history.history['accuracy'], label='Train Accuracy', linewidth=2)
        ax1.plot(self.history.history['val_accuracy'], label='Val Accuracy', linewidth=2)
        ax1.set_title('Model Accuracy', fontsize=12, fontweight='bold')
        ax1.set_xlabel('Epoch')
        ax1.set_ylabel('Accuracy')
        ax1.legend()
        ax1.grid(True, alpha=0.3)
        
        # Loss
        ax2.plot(self.history.history['loss'], label='Train Loss', linewidth=2)
        ax2.plot(self.history.history['val_loss'], label='Val Loss', linewidth=2)
        ax2.set_title('Model Loss', fontsize=12, fontweight='bold')
        ax2.set_xlabel('Epoch')
        ax2.set_ylabel('Loss')
        ax2.legend()
        ax2.grid(True, alpha=0.3)
        
        # Diff Accuracy
        diff = np.array(self.history.history['val_accuracy']) - np.array(self.history.history['accuracy'])
        ax3.plot(diff, color='red', linewidth=2)
        ax3.axhline(y=0, color='black', linestyle='--', alpha=0.5)
        ax3.set_title('Validation - Training Accuracy (Overfitting Check)', fontsize=12, fontweight='bold')
        ax3.set_xlabel('Epoch')
        ax3.set_ylabel('Difference')
        ax3.grid(True, alpha=0.3)
        
        # Combined accuracy
        epochs = range(1, len(self.history.history['accuracy']) + 1)
        ax4.fill_between(epochs, self.history.history['accuracy'], 
                        label='Train', alpha=0.5)
        ax4.fill_between(epochs, self.history.history['val_accuracy'], 
                        label='Validation', alpha=0.5)
        ax4.set_title('Training vs Validation (Filled)', fontsize=12, fontweight='bold')
        ax4.set_xlabel('Epoch')
        ax4.set_ylabel('Accuracy')
        ax4.legend()
        ax4.grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.savefig('training_history.png', dpi=300, bbox_inches='tight')
        print("✅ Training history saved as 'training_history.png'")
        plt.close()
    
    def load_model(self):
        """Load trained model."""
        if os.path.exists(MODEL_PATH):
            try:
                self.model = load_model(MODEL_PATH)
                print(f"✅ Model loaded from {MODEL_PATH}")
                return True
            except Exception as e:
                print(f"❌ Error loading model: {e}")
                return False
        else:
            print(f"❌ Model not found at {MODEL_PATH}")
            print("   Train the model first using option 1.")
            return False
    
    def predict_emotion(self, image_path):
        """Predict emotion from an image file."""
        if self.model is None:
            if not self.load_model():
                return None
        
        try:
            img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
            if img is None:
                print(f"❌ Could not read image: {image_path}")
                return None
            
            img = cv2.resize(img, (IMG_SIZE, IMG_SIZE))
            img = img / 255.0
            img = img.reshape(1, IMG_SIZE, IMG_SIZE, 1)
            
            predictions = self.model.predict(img, verbose=0)
            emotion_idx = np.argmax(predictions[0])
            confidence = predictions[0][emotion_idx]
            emotion = self.emotions[emotion_idx]
            
            return emotion, confidence, predictions[0]
        except Exception as e:
            print(f"❌ Error predicting emotion: {e}")
            return None
    
    def predict_from_camera(self):
        """Real-time emotion prediction from webcam."""
        if self.model is None:
            if not self.load_model():
                return
        
        print("\n🎥 Starting webcam...")
        print("   Press 'q' to quit, 's' to save screenshot")
        
        cap = cv2.VideoCapture(0)
        face_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
        )
        
        frame_count = 0
        
        try:
            while True:
                ret, frame = cap.read()
                if not ret:
                    break
                
                frame_count += 1
                gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
                faces = face_cascade.detectMultiScale(gray, 1.3, 5)
                
                for (x, y, w, h) in faces:
                    face = gray[y:y+h, x:x+w]
                    face = cv2.resize(face, (IMG_SIZE, IMG_SIZE))
                    face_norm = face / 255.0
                    face_tensor = face_norm.reshape(1, IMG_SIZE, IMG_SIZE, 1)
                    
                    predictions = self.model.predict(face_tensor, verbose=0)
                    emotion_idx = np.argmax(predictions[0])
                    confidence = predictions[0][emotion_idx]
                    emotion = self.emotions[emotion_idx]
                    
                    color = (0, 255, 0) if confidence > 0.7 else (0, 165, 255)
                    cv2.rectangle(frame, (x, y), (x+w, y+h), color, 2)
                    
                    label = f"{emotion} ({confidence:.2f})"
                    cv2.putText(frame, label, (x, y-10), 
                              cv2.FONT_HERSHEY_SIMPLEX, 0.9, color, 2)
                
                # Show FPS
                if frame_count % 30 == 0:
                    cv2.putText(frame, "Press 'q' to quit, 's' to save", (10, 30),
                              cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
                
                cv2.imshow('Emotion Detection - Press Q to Quit', frame)
                
                key = cv2.waitKey(1) & 0xFF
                if key == ord('q'):
                    break
                elif key == ord('s'):
                    cv2.imwrite(f'screenshot_{datetime.now().strftime("%Y%m%d_%H%M%S")}.png', frame)
                    print("✅ Screenshot saved")
        
        finally:
            cap.release()
            cv2.destroyAllWindows()
            print("✅ Webcam closed")
    
    def show_menu(self):
        """Display interactive menu."""
        while True:
            print("\n" + "="*50)
            print("👤 FACIAL EXPRESSION RECOGNITION CHATBOT")
            print("="*50)
            print("\n📋 Menu Options:")
            print("  1️⃣  Train model on training data")
            print("  2️⃣  Evaluate model on test data")
            print("  3️⃣  Predict emotion from image file")
            print("  4️⃣  Real-time emotion detection (webcam)")
            print("  5️⃣  Show training history plots")
            print("  6️⃣  Exit\n")
            
            choice = input("Enter your choice (1-6): ").strip()
            
            if choice == '1':
                self.menu_train()
            elif choice == '2':
                self.menu_evaluate()
            elif choice == '3':
                self.menu_predict_image()
            elif choice == '4':
                self.predict_from_camera()
            elif choice == '5':
                self.plot_training_history()
            elif choice == '6':
                print("\n👋 Goodbye! Thank you for using Facial Expression Chatbot.\n")
                break
            else:
                print("❌ Invalid choice. Please enter 1-6.")
    
    def menu_train(self):
        """Menu option 1: Train model"""
        train_folder = input("\nEnter training data folder path (default: ./train): ").strip() or "./train"
        test_folder = input("Enter test data folder path (default: ./test): ").strip() or "./test"
        
        train_images, train_labels, test_images, test_labels = self.prepare_data(train_folder, test_folder)
        
        if train_images is None:
            print("❌ Failed to load data")
            return
        
        self.train(train_images, train_labels, test_images, test_labels)
        print("\n✅ Training completed!")
    
    def menu_evaluate(self):
        """Menu option 2: Evaluate model"""
        test_folder = input("\nEnter test data folder path (default: ./test): ").strip() or "./test"
        
        if self.model is None:
            if not self.load_model():
                return
        
        _, _, test_images, test_labels = self.prepare_data("./train", test_folder)
        
        if test_images is not None:
            self.evaluate(test_images, test_labels)
    
    def menu_predict_image(self):
        """Menu option 3: Predict from image"""
        image_path = input("\nEnter image file path: ").strip()
        
        if not os.path.exists(image_path):
            print(f"❌ File not found: {image_path}")
            return
        
        result = self.predict_emotion(image_path)
        if result is not None:
            emotion, confidence, probs = result
            print(f"\n✅ Prediction Result:")
            print(f"   Emotion: {emotion}")
            print(f"   Confidence: {confidence:.4f} ({confidence*100:.2f}%)")
            print(f"\n📊 All Probabilities:")
            for e, p in zip(self.emotions, probs):
                bar_length = int(p * 30)
                bar = '█' * bar_length + '░' * (30 - bar_length)
                print(f"   {e:10} [{bar}] {p:.4f}")


def main():
    """Main entry point."""
    print("\n" + "="*50)
    print("🤖 FACIAL EXPRESSION CHATBOT v1.0")
    print("   Stress Detection System")
    print("="*50)
    
    chatbot = FacialExpressionChatbot()
    chatbot.show_menu()


if __name__ == "__main__":
    main()
