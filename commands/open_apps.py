import os

def open_application(command):
    if "notepad" in command:
        os.system("start notepad")
        return "Opening Notepad."
    elif "chrome" in command:
        os.system("start chrome")
        return "Opening Chrome."
    elif "vs code" in command or "code" in command:
        os.system("code")
        return "Opening VS Code."
    else:
        return "I can't open that yet."
