from flask import Flask, render_template, request, jsonify
import google.generativeai as g

app = Flask(__name__)

# ---- Gemini Setup ----
g.configure(api_key="AIzaSyBzmL-27KgYzqjTHZAZgPxiQP1q6XzYu4E")
model = g.GenerativeModel("gemini-2.5-flash")

Chat = []  # conversation memory

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message", "")
    if user_message.strip().lower() == "exit":
        return jsonify({"reply": "Chat ended. Thank you!"})
    
    Chat.append({"role": "user", "parts": user_message})
    
    try:
        response = model.generate_content(Chat)
        reply = response.text
    except Exception as e:
        reply = f"[Error: {e}]"
    
    Chat.append({"role": "model", "parts": reply})
    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(debug=True)
