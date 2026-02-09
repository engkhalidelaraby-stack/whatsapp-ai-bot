import os
from flask import Flask, request, jsonify
from openai import OpenAI

app = Flask(__name__)

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

@app.route("/")
def home():
    return "✅ WhatsApp AI Bot is running!"

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.json
    
    try:
        message = data["message"]
    except:
        return jsonify({"status": "no message"})
    
    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "system", "content": "انت مساعد ذكي تتحدث العربية بطلاقة."},
            {"role": "user", "content": message}
        ]
    )

    reply = response.choices[0].message.content

    return jsonify({
        "reply": reply
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
