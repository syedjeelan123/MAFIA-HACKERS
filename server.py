from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "MAFIA AI Backend is running!"

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    message = data.get("message", "")

    return jsonify({
        "reply": "MAFIA AI received: " + message
    })

if __name__ == "__main__":
    app.run()
