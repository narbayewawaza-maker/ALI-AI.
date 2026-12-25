import os
from flask import Flask, jsonify, request, send_file
from openai import OpenAI

app = Flask(__name__, static_folder=None)
MAX_MESSAGES = 16
MAX_CHARS = 4000

@app.get("/")
def home():
    return send_file("index.html")

@app.get("/health")
def health():
    return jsonify({"status": "ok", "app": "ALI AI"})

@app.post("/api/chat")
def chat():
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return jsonify({
            "error": "Сервер ALI AI запущен, но владелец ещё не добавил ключ ИИ."
        }), 503

    data = request.get_json(silent=True) or {}
    messages = data.get("messages")
    if not isinstance(messages, list) or not messages:
        return jsonify({"error": "Добавь сообщение и попробуй снова."}), 400

    clean_messages = []
    for item in messages[-MAX_MESSAGES:]:
        if not isinstance(item, dict):
            continue
        role = item.get("role")
        content = item.get("content")
        if role not in ("user", "assistant") or not isinstance(content, str):
            continue
        content = content.strip()[:MAX_CHARS]
        if content:
            clean_messages.append({"role": role, "content": content})

    if not clean_messages or clean_messages[-1]["role"] != "user":
        return jsonify({"error": "Последнее сообщение должно быть от пользователя."}), 400

    try:
        client = OpenAI(api_key=api_key)
        response = client.responses.create(
            model=os.getenv("OPENAI_MODEL", "gpt-6-luna"),
            instructions=(
                "You are ALI AI, a helpful, careful assistant. "
                "Reply in the language used by the user: Russian or Turkmen. "
                "Be clear, age-appropriate, and concise. "
                "Do not claim to be ChatGPT or OpenAI."
            ),
            input=clean_messages
        )
        return jsonify({"reply": response.output_text})
    except Exception:
        app.logger.exception("AI request failed")
        return jsonify({
            "error": "Не удалось получить ответ от ИИ. Проверь настройки сервера и попробуй позже."
        }), 502

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "10000")))
