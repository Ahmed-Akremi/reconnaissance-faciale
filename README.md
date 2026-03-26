# Facial Emotion AI + Leo Chatbot

An AI project that combines facial emotion recognition with an interactive chatbot experience.  
It includes a CNN model for classifying 7 emotions from 48x48 grayscale images and a second module, Leo, that analyzes sensor-style events to estimate suspicious movement patterns.

## What this project does

- Trains and evaluates a CNN emotion classifier
- Detects 7 classes: angry, disgust, fear, happy, neutral, sad, surprise
- Saves model artifacts and metadata for reuse
- Provides an interactive command-line chatbot for event analysis
- Tracks session statistics and risk levels

## Tech stack

- Python
- TensorFlow / Keras
- NumPy
- OpenCV
- scikit-learn
- Matplotlib
- Seaborn

## Dataset format

The project expects two main folders:
- train
- test

Each contains one subfolder per emotion class:
- angry
- disgust
- fear
- happy
- neutral
- sad
- surprise

## Quick start

1. Install dependencies:

    pip install -r requirements.txt

2. Run the facial emotion pipeline:

    python app.py

3. Run the chatbot module:

    python leo_chatbot.py

4. Run tests:

    python test_leo.py

## Main scripts

- app.py: training, evaluation, and model management for facial emotion recognition
- leo_chatbot.py: interactive chatbot for sensor event analysis
- test_leo.py: quick tests and demo scenarios

## Outputs

- Trained model file
- Metadata about the model and training
- Optional training history and performance reports
- Session-level movement analysis in chatbot mode

## Use cases

- Emotion-aware AI demos
- Introductory computer vision projects
- Practical CNN training and evaluation workflow
- Interactive AI chatbot experimentation

## Future improvements

1. Add webcam real-time inference
2. Improve model generalization with larger datasets
3. Add a simple web interface
4. Export richer evaluation dashboards

