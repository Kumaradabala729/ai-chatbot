from flask import Flask, request, jsonify, render_template
import requests

app = Flask(__name__)

chat_history = []

# AI chatbot using Ollama
def chatbot_response(user_input):
    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "llama3",
                "prompt": user_input,
                "stream": False
            }
        )
        return response.json()["response"]
    except:
        return "Error connecting to AI 😢"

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
    app.run(debug=True)