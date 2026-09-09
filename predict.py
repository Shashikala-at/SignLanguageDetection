import cv2
import numpy as np
import pickle
import mediapipe as mp

from utils.speech import speak
from utils.sentence_builder import SentenceBuilder
from utils.logger import log_prediction

# ----------------------------
# Load Trained Model
# ----------------------------
with open("models/sign_model.pkl", "rb") as f:
    model = pickle.load(f)

# ----------------------------
# MediaPipe Hands
# ----------------------------
mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

# ----------------------------
# Webcam
# ----------------------------
cap = cv2.VideoCapture(0)

previous_prediction = ""
stable_prediction = ""
stable_count = 0

sentence = SentenceBuilder()

with mp_hands.Hands(
    max_num_hands=2,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
) as hands:

    while True:

        ret, frame = cap.read()

        if not ret:
            break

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
                    landmarks.extend([lm.x, lm.y, lm.z])

            # One hand detected
            if len(landmarks) == 63:
                landmarks.extend([0] * 63)

            if len(landmarks) == 126:

                features = np.array(landmarks).reshape(1, -1)

                prediction = model.predict(features)[0]

                probabilities = model.predict_proba(features)[0]

                confidence = np.max(probabilities) * 100

        # ----------------------------
        # Stable Prediction
        # ----------------------------
        if prediction == stable_prediction:
            stable_count += 1
        else:
            stable_prediction = prediction
            stable_count = 0

        # ----------------------------
        # Speak & Log only once
        # ----------------------------
        if stable_count == 15 and prediction != previous_prediction:

            print(f"Speaking: {prediction} ({confidence:.2f}%)")

            speak(prediction)

            sentence.add_word(prediction)

            log_prediction(prediction, confidence)

            previous_prediction = prediction

        # ----------------------------
        # Top Information Panel
        # ----------------------------
        cv2.rectangle(frame, (0, 0), (900, 180), (0, 0, 0), -1)

        cv2.putText(
            frame,
            f"Prediction : {prediction}",
            (15, 35),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.9,
            (0, 255, 0),
            2
        )

        cv2.putText(
            frame,
            f"Confidence : {confidence:.2f}%",
            (15, 75),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (255, 255, 0),
            2
        )

        cv2.putText(
            frame,
            "Sentence :",
            (15, 120),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 255),
            2
        )

        cv2.putText(
            frame,
            sentence.get_sentence(),
            (150, 120),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (255, 255, 255),
            2
        )

        cv2.putText(
            frame,
            "S = Speak Sentence | C = Clear | Q = Quit",
            (15, 160),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (200, 200, 200),
            1
        )

        cv2.imshow("Indian Sign Language Detection", frame)

        key = cv2.waitKey(1) & 0xFF

        if key == ord("q"):
            break

        elif key == ord("c"):
            sentence.clear()
            previous_prediction = ""
            print("Sentence Cleared")

        elif key == ord("s"):

            full_sentence = sentence.get_sentence()

            if full_sentence:
                speak(full_sentence)

cap.release()
cv2.destroyAllWindows()