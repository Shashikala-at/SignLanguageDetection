
import cv2
import mediapipe as mp
import numpy as np
import pickle

from utils.logger import log_prediction

# -------------------------------------------------
# Load Trained Model
# -------------------------------------------------

with open("models/sign_model.pkl", "rb") as f:
    model = pickle.load(f)

# -------------------------------------------------
# MediaPipe Hands
# -------------------------------------------------

mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    max_num_hands=2,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

# -------------------------------------------------
# Stable Prediction Variables
# -------------------------------------------------

previous_prediction = ""
stable_prediction = ""
stable_count = 0
last_logged_prediction = ""

STABLE_FRAMES = 15

# -------------------------------------------------
# Recognition
# -------------------------------------------------

def recognize(frame):

    global previous_prediction
    global stable_prediction
    global stable_count
    global last_logged_prediction

    frame = cv2.flip(frame, 1)

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    results = hands.process(rgb)

    prediction = "No Sign"
    confidence = 0.0

    landmarks = []

    if results.multi_hand_landmarks:

        for hand_landmarks in results.multi_hand_landmarks:

            mp_draw.draw_landmarks(
                frame,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS
            )

            for lm in hand_landmarks.landmark:
                landmarks.extend([
                    lm.x,
                    lm.y,
                    lm.z
                ])

        # One hand detected
        if len(landmarks) == 63:
            landmarks.extend([0] * 63)

        if len(landmarks) == 126:

            features = np.array(
                landmarks
            ).reshape(1, -1)

            prediction = model.predict(features)[0]

            probabilities = model.predict_proba(features)[0]

            confidence = np.max(probabilities) * 100

            # -------------------------
            # Stable Prediction
            # -------------------------

            if prediction == stable_prediction:

                stable_count += 1

            else:

                stable_prediction = prediction

                stable_count = 0

            # -------------------------
            # Log only after stable prediction
            # -------------------------

            if (
                stable_count >= STABLE_FRAMES
                and prediction != "No Sign"
                and prediction != last_logged_prediction
            ):

                log_prediction(
                    prediction,
                    confidence
                )

                print(
                    f"Logged: {prediction} ({confidence:.2f}%)"
                )

                last_logged_prediction = prediction

                stable_count = 0

    else:

        # Reset when no hand is detected

        stable_prediction = ""
        stable_count = 0
        last_logged_prediction = ""

    return frame, prediction, confidence
