import os
import numpy as np

DATA_PATH = "dataset"

actions = ["HELLO", "THANKYOU", "YES", "NO", "PLEASE", "HELP"]

for action in actions:

    folder = os.path.join(DATA_PATH, action)

    print(f"\n{action}")

    for file in os.listdir(folder):

        if file.endswith(".npy"):

            data = np.load(
                os.path.join(folder, file)
            )

            print(len(data))
            break