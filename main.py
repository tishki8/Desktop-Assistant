from utils.speak import speak
from utils.listen import listen
from utils.process import process_command

def main():
    welcome_message = "Hi! I am Kairo. How can I help you today?"
    speak(welcome_message)

    while True:
        user_input = listen()

        if user_input:
            response = process_command(user_input)
        else:
            response = "Sorry, I didn't catch that."

        speak(response)

        if "bye" in (user_input or "").lower():
            speak("Goodbye!")
            break

if __name__ == "__main__":
    main()
