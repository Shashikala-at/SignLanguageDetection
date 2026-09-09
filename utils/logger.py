import csv
import os
from datetime import datetime

LOG_FILE = "logs/history.csv"

def log_prediction(sign, confidence):
    if sign == "No Sign":
        return

    file_exists = os.path.exists(LOG_FILE)

    with open(LOG_FILE, "a", newline="") as file:
        writer = csv.writer(file)

        if not file_exists or os.path.getsize(LOG_FILE) == 0:
            writer.writerow(["Time", "Sign", "Confidence"])

        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            sign,
            f"{confidence:.2f}%"
        ])