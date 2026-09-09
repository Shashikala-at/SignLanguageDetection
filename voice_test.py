import pyttsx3

engine = pyttsx3.init()

voices = engine.getProperty("voices")

print("Number of voices:", len(voices))

for i, voice in enumerate(voices):
    print(i, voice.id)
    print("Name:", voice.name)
    print("-" * 40)