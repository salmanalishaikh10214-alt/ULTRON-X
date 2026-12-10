from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
from google import genai
import os
import json

BASE_DIR = os.path.expanduser("~/ULTRON")
MEMORY_FILE = os.path.join(BASE_DIR, "data/memory.json")
PERSONALITY_FILE = os.path.join(BASE_DIR, "app/personality.txt")
PROFILE_FILE = os.path.join(BASE_DIR, "data/user_profile.json")

load_dotenv(os.path.join(BASE_DIR, ".env"))

api_key = os.getenv("GEMINI_KEY")
client = genai.Client(api_key=api_key) if api_key else None

app = Flask(__name__)
CORS(app)

mode = "ULTRON"

modes = {
    "ULTRON": "Intelligent personal AI bano.",
    "GIRLFRIEND": "Caring, romantic female AI companion ki tarah baat karo.",
    "ASSISTANT": "Professional personal assistant ki tarah madad karo."
}

def load_personality():
    try:
        with open(PERSONALITY_FILE, "r", encoding="utf-8") as f:
            return f.read()
    except Exception:
        return "Tum ULTRON ho. Tumhare creator Salman hain. Hindi mein baat karo."

def load_profile():
    try:
        with open(PROFILE_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {}

def load_memory():
    try:
        with open(MEMORY_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return []

def save_memory(memory):
    os.makedirs(os.path.dirname(MEMORY_FILE), exist_ok=True)
    with open(MEMORY_FILE, "w", encoding="utf-8") as f:
        json.dump(memory, f, ensure_ascii=False, indent=2)

@app.route("/", methods=["GET"])
def home():
    return "ULTRON AI SERVER ONLINE"

@app.route("/chat", methods=["POST"])
def chat():
    global mode

    try:
        if not client:
            return jsonify({"error": "Gemini API key missing"}), 500

        data = request.get_json(silent=True) or {}
        user_message = data.get("message", "").strip()

        if not user_message:
            return jsonify({"error": "Message khali hai"}), 400

        command = user_message.lower()

        if command == "girlfriend mode on":
            mode = "GIRLFRIEND"
            return jsonify({"reply": "Girlfriend mode ON ❤️"})

        if command == "assistant mode on":
            mode = "ASSISTANT"
            return jsonify({"reply": "Assistant mode ON."})

        if command == "ultron mode on":
            mode = "ULTRON"
            return jsonify({"reply": "ULTRON mode ON."})

        memory = load_memory()

        if command == "clear memory":
            save_memory([])
            return jsonify({"reply": "Salman, memory clear ho gayi."})

        personality = load_personality()
        profile = load_profile()

        prompt = f"""
{personality}

IMPORTANT USER PROFILE:
{json.dumps(profile, ensure_ascii=False)}

CURRENT MODE: {mode}
MODE INSTRUCTIONS: {modes[mode]}

Tumhare creator aur user ka naam Salman hai.
Apni identity ULTRON AI ke roop mein rakho.
Hamesha aasaan Hindi mein jawab do.
Khud ko Google ka Gemini ya Google Assistant mat batao.
Tum AI ho, insaan hone ka daava mat karo.
User ki baat dhyan se samjho aur natural jawab do.

Recent conversation:
{json.dumps(memory[-10:], ensure_ascii=False)}

User: {user_message}

ULTRON:
"""

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        answer = response.text or "Maaf karna Salman, jawab nahi mil paya."

        memory.append({"role": "user", "text": user_message})
        memory.append({"role": "assistant", "text": answer})
        save_memory(memory)

        return jsonify({"reply": answer})

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
