import cv2
import numpy as np
import os
import mediapipe as mp

actions = {
    ord('h'): 'HELLO',
    ord('t'): 'THANKYOU',
    ord('y'): 'YES',
    ord('n'): 'NO',
    ord('p'): 'PLEASE',
    ord('l'): 'HELP'
}

DATA_PATH = "dataset"

mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils

sample_count = {
    "HELLO": 0,
    "THANKYOU": 0,
    "YES": 0,
    "NO": 0,
    "PLEASE": 0,
    "HELP": 0
}

cap = cv2.VideoCapture(0)

with mp_hands.Hands(
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
) as hands:

    while cap.isOpened():

        ret, frame = cap.read()

        if not ret:
            break

        image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = hands.process(image)
        image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)

        landmarks = []

        if results.multi_hand_landmarks:

            for hand_landmarks in results.multi_hand_landmarks:

                mp_drawing.draw_landmarks(
                    image,
                    hand_landmarks,
                    mp_hands.HAND_CONNECTIONS
                )

                for lm in hand_landmarks.landmark:
                    landmarks.extend([lm.x, lm.y, lm.z])

        cv2.putText(
            image,
            "H=HELLO T=THANKYOU Y=YES N=NO P=PLEASE L=HELP",
            (10, 30),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (0, 255, 0),
            2
        )

        cv2.putText(
            image,
            "Press Q to Exit",
            (10, 60),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (0, 255, 255),
            2
        )

        key = cv2.waitKey(1) & 0xFF

        if key in actions and len(landmarks) > 0:

            action = actions[key]

            filename = os.path.join(
                DATA_PATH,
                action,
                f"{sample_count[action]}.npy"
            )

            np.save(filename, np.array(landmarks))

            sample_count[action] += 1

            print(
                f"Saved {action} sample {sample_count[action]}"
            )

        if key == ord('q'):
            break

        cv2.imshow("ISL Dataset Collection", image)

cap.release()
cv2.destroyAllWindows()