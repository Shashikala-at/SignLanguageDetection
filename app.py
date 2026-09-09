import cv2
from mediapipe.python.solutions import holistic

from utils.mediapipe_detection import (
    mediapipe_detection,
    draw_landmarks
)

cap = cv2.VideoCapture(0)

with holistic.Holistic(
        min_detection_confidence=0.5,
        min_tracking_confidence=0.5
) as model:

    while cap.isOpened():

        ret, frame = cap.read()

        if not ret:
            break

        image, results = mediapipe_detection(
            frame,
            model
        )

        draw_landmarks(image, results)

        cv2.putText(
            image,
            "Sign Language Detection",
            (10, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2
        )

        cv2.imshow(
            "Sign Language AI",
            image
        )

        if cv2.waitKey(10) & 0xFF == ord('q'):
            break

cap.release()
cv2.destroyAllWindows()