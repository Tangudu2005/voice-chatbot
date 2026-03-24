from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/chat', methods=['POST'])
def chat():
    user_message = request.json['message']

    # Simple reply logic (API lekunda)
    if "hello" in user_message.lower():
        reply = "Hello! How can I help you?"
    elif "your name" in user_message.lower():
        reply = "I am your voice chatbot."
    else:
        reply = "You said: " + user_message

    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run()