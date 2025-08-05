from datetime import datetime

def get_greeting():
    hour = datetime.now().hour
    if hour < 12:
        return "Good morning, Tishya."
    elif 12 <= hour < 18:
        return "Good afternoon, Tishya."
    else:
        return "Good evening, Tishya."
