import win32com.client

speaker = win32com.client.Dispatch("SAPI.SpVoice")

last_word = ""

def speak(text):
    global last_word

    if text != last_word:
        speaker.Speak(str(text))
        last_word = text