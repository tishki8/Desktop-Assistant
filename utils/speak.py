import pyttsx3

# ✅ Initialize the engine once
engine = pyttsx3.init()
engine.setProperty('rate', 160)  # Optional: slower = clearer

def speak(text):
    print(f"🧠 Kairo says: {text}")  # Print once here
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()
