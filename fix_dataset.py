import os
import numpy as np

DATASET_PATH = "dataset"

actions = ["HELLO", "THANKYOU", "YES", "NO", "PLEASE", "HELP"]

for action in actions:

    folder = os.path.join(DATASET_PATH, action)

    for file in os.listdir(folder):

        if file.endswith(".npy"):

            filepath = os.path.join(folder, file)

            data = np.load(filepath)

            if len(data) == 63:
                data = np.concatenate(
                    [data, np.zeros(63)]
                )

                np.save(filepath, data)

print("Dataset fixed successfully!")