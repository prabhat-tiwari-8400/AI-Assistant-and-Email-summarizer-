from flask import Flask, render_template, request, jsonify
import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

api_key = os.getenv("GROQ_API_KEY")
client = Groq(api_key=api_key)

@app.route("/")
def hello_world():
    return render_template("index.html")

@app.route("/ask", methods=["POST"])
def ask():
    try:
        if not api_key:
            return jsonify({"response": "ERROR: .env file se GROQ_API_KEY nahi mili!"})
            
        question = request.form.get("Question") or request.form.get("question")
        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {"role": "system", "content": "Act like a helpful assistant."},
                {"role": "user", "content": question}
            ],
            temperature=0.3,
            max_tokens=1024
        )
        answer = response.choices[0].message.content.strip()
        return jsonify({"response": answer})
    except Exception as e:
        return jsonify({"response": f"PYTHON ERROR: {str(e)}"})

@app.route("/summarize", methods=["POST"])
def summarize():
    try:
        if not api_key:
            return jsonify({"response": "ERROR: .env file se GROQ_API_KEY nahi mili!"})

        email_text = request.form.get("email")
        prompt = f"Summarize the following email in 2-3 sentences: {email_text}"
        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {"role": "system", "content": "Act like a helpful assistant."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.3,
            max_tokens=512
        )
        summary = response.choices[0].message.content.strip()
        return jsonify({"response": summary})
    except Exception as e:
        return jsonify({"response": f"PYTHON ERROR: {str(e)}"})

if __name__ == "__main__":
    app.run(debug=True)
