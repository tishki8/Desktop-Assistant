import requests
import webbrowser

def process_command(command):
    command = command.lower().strip()

    # Handle "open" command
    if command.startswith("open "):
        site = command.replace("open ", "").strip()
        if not site.startswith("http"):
            site = f"https://{site}.com"
        try:
            webbrowser.open(site)
            return f"🌐 Opening {site}..."
        except Exception as e:
            return f"❌ Couldn't open {site}: {e}"

    # Send to TinyLlama via Ollama API
    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "tinyllama",
                "prompt": command,
                "stream": False
            },
            timeout=30
        )
        response.raise_for_status()
        data = response.json()
        return data.get("response", "🤖 No response from TinyLlama.").strip()

    except requests.exceptions.Timeout:
        return "⏱️ Timeout while waiting for TinyLlama's response."

    except requests.exceptions.ConnectionError:
        return "❌ Cannot connect to TinyLlama. Is Ollama running?"

    except Exception as e:
        return f"⚠️ Unexpected error: {e}"
