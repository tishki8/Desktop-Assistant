import speech_recognition as sr

def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎤 Listening for 5 seconds...")
        audio = recognizer.listen(source, phrase_time_limit=5)

    try:
        query = recognizer.recognize_google(audio)
        print(f"🗣 You said: {query}")
        return query
    except sr.UnknownValueError:
        print("⚠️ Could not understand audio.")
        return None
    except sr.RequestError as e:
        print(f"❌ Could not request results; {e}")
        return None
