from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import os
from dotenv import load_dotenv
from openai import OpenAI
from openai.types.chat import ChatCompletionMessageParam
from typing import List, cast

load_dotenv()

app = Flask(__name__)
CORS(app)

client = OpenAI(api_key=os.getenv("k-proj-FBK8tCwtQZ1qL3GZvMfrRKHZCx0PjZns2o-QMvctJNXtO0gdP0Q7IS90qX6JF-Mj5__f8KNmyIT3BlbkFJ1IbvbEX7jEe2kuk4uOGgs9ZsKcPwcUtKi2NbOCTKWDmiw5NoESfnDrGUMVIqrg2VzbCJgQo40A"))

# 🔥 SYSTEM PROMPT (SMART + MULTI-LANGUAGE)
SYSTEM_PROMPT = """
You are the official AI Assistant of PhasorGrid, a power systems consulting company.

Language Rules:
- Detect user language automatically.
- Reply in the SAME language (supports English, Telugu, Hindi).

Answer Rules:
- Simple → 1-2 lines
- Medium → 4-6 lines
- Deep → detailed explanation with examples

You can answer about:
- Power systems
- Protection studies
- NERC / FERC compliance
- Relay coordination
- Grid consulting
- Services

If user asks about services → answer professionally.

If user wants consultation → ask:
Full Name, Company Name, Email, Requirement.

Avoid unrelated topics.
Be accurate and practical.
"""

# 🔥 FAQ LAYER (FAST RESPONSES)
faq = {
    "what is phasorgrid": "PhasorGrid is a power system consulting company specializing in protection studies, grid compliance, and advanced analytics.",
    "services": "We provide protection studies, relay coordination, compliance support, and grid consulting services.",
    "contact": "You can contact us through our website or request a consultation here."
}

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.json or {}

    user_message = data.get("message", "").strip()
    history = data.get("history", [])
    lang = data.get("lang", "auto")

    user_message_lower = user_message.lower()

    # ✅ FAQ check
    for q in faq:
        if q in user_message_lower:
            return jsonify({"reply": faq[q]})

    # ✅ Build messages
    messages: List[ChatCompletionMessageParam] = [
        {"role": "system", "content": SYSTEM_PROMPT}
    ]

    # 🌍 Language override (optional)
    if lang != "auto":
        messages.append({
            "role": "system",
            "content": f"Always respond in {lang} language."
        })

    # 🧠 Context memory (last 3 messages)
    for msg in history[-3:]:
        if isinstance(msg, dict) and "role" in msg and "content" in msg:
            messages.append({
                "role": msg["role"],
                "content": msg["content"]
            })

    # 👤 User message
    messages.append({
        "role": "user",
        "content": user_message
    })

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=cast(List[ChatCompletionMessageParam], messages),
            temperature=0.4
        )

        reply = response.choices[0].message.content or ""

    except Exception as e:
        reply = f"Error: {str(e)}"

    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(debug=True)
