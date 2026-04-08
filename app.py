from flask import Flask, request, jsonify, render_template
import random

app = Flask(__name__)

chat_history = []

def chatbot_response(user_input):
    responses = [
        "That's interesting 😄",
        "Tell me more!",
        "Nice 👍",
        "I see 👀",
        "Can you explain more?"
    ]
    return random.choice(responses)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get", methods=["POST"])
def get_bot_response():
    user_input = request.json["message"]
    reply = chatbot_response(user_input)

    chat_history.append({"user": user_input, "bot": reply})

    return jsonify({"reply": reply})

@app.route("/history")
def history():
    return jsonify(chat_history)

if __name__ == "__main__":
    app.run()