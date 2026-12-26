import os
import requests
from flask import Flask, request

app = Flask(__name__)

BOT_TOKEN = os.environ["BOT_TOKEN"]
GEMINI_KEY = os.environ["GEMINI_KEY"]

TELEGRAM = f"https://api.telegram.org/bot{BOT_TOKEN}"

@app.route("/", methods=["GET"])
def home():
    return "AI WEB AGENCY IS ONLINE!"

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.json

    if "message" not in data:
        return "OK"

    msg = data["message"]
    chat_id = msg["chat"]["id"]
    text = msg.get("text", "")

    if text == "/start":
        answer = "Salom! AI Web Agency xizmatiga xush kelibsiz. Qanday sayt kerak?"
    else:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={GEMINI_KEY}"

        response = requests.post(url, json={
            "contents": [{
                "parts": [{"text": text}]
            }]
        })

        result = response.json()
        answer = result["candidates"][0]["content"]["parts"][0]["text"]

    requests.post(f"{TELEGRAM}/sendMessage", json={
        "chat_id": chat_id,
        "text": answer
    })

    return "OK"
