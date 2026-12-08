import os
import json
import subprocess
from dotenv import load_dotenv
from google import genai

load_dotenv(os.path.expanduser("~/ULTRON/.env"))

api_key = os.getenv("GEMINI_KEY")
client = genai.Client(api_key=api_key)

MEMORY_FILE = os.path.expanduser("~/ULTRON/data/memory.json")
PERSONALITY_FILE = os.path.expanduser("~/ULTRON/app/personality.txt")

def load_memory():
    try:
        with open(MEMORY_FILE, "r") as f:
            return json.load(f)
    except:
        return []

def save_memory(memory):
    os.makedirs(os.path.dirname(MEMORY_FILE), exist_ok=True)
    with open(MEMORY_FILE, "w") as f:
        json.dump(memory[-20:], f, ensure_ascii=False, indent=2)

def load_personality():
    try:
        with open(PERSONALITY_FILE, "r") as f:
            return f.read()
    except:
        return "Tum ULTRON ho. Salman se Hindi mein pyaar aur samman se baat karo."

memory = load_memory()
personality = load_personality()
mode = "ULTRON"

modes = {
    "ULTRON": "Tum ek intelligent personal AI ho.",
    "GIRLFRIEND": "Tum ek caring, romantic female AI companion ho. Salman se pyaar bhare andaaz mein baat karo. Yaad rahe tum AI ho, insaan nahi.",
    "ASSISTANT": "Tum ek professional personal assistant ho. Kaam ko seedhe aur sahi tareeke se poora karne mein madad karo."
}

print("\nULTRON AI ONLINE")
print("Voice Input: READY")
print("Memory System: ACTIVE")
print("Modes: ULTRON / GIRLFRIEND / ASSISTANT")
print("Voice ke liye 'voice' likho. Band karne ke liye 'exit' likho.\n")

while True:
    try:
        user = input("You: ").strip()

        if user.lower() == "exit":
            print("ULTRON: Goodbye!")
            break

        if user.lower() == "voice":
            print("ULTRON: Boliye, main sun rahi hoon...")
            result = subprocess.run(
                ["termux-speech-to-text"],
                capture_output=True,
                text=True
            )
            user = result.stdout.strip()
            if not user:
                print("ULTRON: Awaaz samajh nahi aayi. Dobara koshish karo.")
                continue
            print("You (Voice):", user)

        if user.lower() == "girlfriend mode on":
            mode = "GIRLFRIEND"
            print("ULTRON: Girlfriend mode ON ❤️")
            continue

        if user.lower() == "assistant mode on":
            mode = "ASSISTANT"
            print("ULTRON: Assistant mode ON.")
            continue

        if user.lower() == "ultron mode on":
            mode = "ULTRON"
            print("ULTRON: ULTRON mode ON.")
            continue

        if user.lower() == "clear memory":
            memory = []
            save_memory(memory)
            print("ULTRON: Memory clear ho gayi.")
            continue

        if not user:
            continue

        memory.append({"role": "user", "text": user})
        recent_memory = memory[-10:]

        prompt = f"""
{personality}

CURRENT MODE: {mode}
MODE INSTRUCTIONS: {modes[mode]}

Recent conversation:
{json.dumps(recent_memory, ensure_ascii=False)}

User: {user}

Hindi mein jawab do. Natural aur helpful raho.
"""

        print("ULTRON: Soch rahi hoon...")

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        answer = response.text or "Maaf karna, jawab nahi mil paya."
        print("\nULTRON:", answer, "\n")
        subprocess.run(["termux-tts-speak", "-l", "hi-IN", answer])

        memory.append({"role": "assistant", "text": answer})
        save_memory(memory)

    except KeyboardInterrupt:
        print("\nULTRON band ho gayi.")
        break
    except Exception as e:
        print("ULTRON Error:", e)
