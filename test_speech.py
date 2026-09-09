from utils.speech import speak
import time

words = ["Hello", "Yes", "Help", "Thank You", "Please", "No"]

for word in words:
    print("Speaking:", word)
    speak(word)
    time.sleep(2)