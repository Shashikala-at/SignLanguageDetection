import os

actions = ["HELLO", "THANKYOU", "YES", "NO", "PLEASE", "HELP"]

DATA_PATH = "dataset"

for action in actions:

    path = os.path.join(DATA_PATH, action)

    if not os.path.exists(path):
        os.makedirs(path)

print("Dataset folders ready!")