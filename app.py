"""Web page and API for the FAQ chatbot."""
from flask import Flask, jsonify, render_template, request

from chatbot import load_bot

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 10_000
bot = load_bot()


@app.get("/")
def index():
    return render_template("index.html")


@app.post("/chat")
def chat():
    body = request.get_json(silent=True)
    message = body.get("message") if isinstance(body, dict) else None
    if not isinstance(message, str) or not message.strip():
        return jsonify(error="Send JSON with a 'message' field."), 400
    return jsonify(response=bot.answer(message))


if __name__ == "__main__":
    app.run()
