from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
from google import genai
import os

load_dotenv(os.path.expanduser("~/ULTRON/.env"))

api_key = os.getenv("GEMINI_KEY")

app = Flask(__name__)
CORS(app)

client = genai.Client(api_key=api_key)

@app.route("/chat", methods=["POST"])
def chat():
    try:
        data = request.get_json()
        user_message = data.get("message", "")

        if not user_message.strip():
            return jsonify({"error": "Message khali hai"}), 400

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=user_message
        )

        return jsonify({
            "reply": response.text or "Jawab nahi mil paya."
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/")
def home():
    return "ULTRON AI SERVER ONLINE"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
