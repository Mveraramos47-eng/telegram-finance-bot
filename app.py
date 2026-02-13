import os
import requests
from flask import Flask, request

app = Flask(__name__)

TOKEN = os.environ.get("TELEGRAM_TOKEN")
TELEGRAM_URL = f"https://api.telegram.org/bot{TOKEN}/sendMessage"

@app.route("/")
def home():
    return "Bot activo"

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.json
    
    if "message" in data:
        chat_id = data["message"]["chat"]["id"]
        text = data["message"].get("text", "")

        response_text = f"Recibí tu mensaje: {text}"

        requests.post(TELEGRAM_URL, json={
            "chat_id": chat_id,
            "text": response_text
        })

    return "ok"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
