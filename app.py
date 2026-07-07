from flask import Flask, render_template, request
from groq import Groq
import os

app = Flask(__name__)

api_key = os.environ.get("GROQ_API_KEY")
client = Groq(api_key=api_key)

@app.route("/", methods=["GET", "POST"])
def index():
    risposta = ""
    email = ""
    if request.method == "POST":
        email = request.form["email"]
        result = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "user",
                    "content": f"""Sei un assistente commerciale professionale italiano.
Genera una risposta email professionale a questa email ricevuta:

{email}

Rispondi in italiano, in modo cordiale e professionale."""
                }
            ]
        )
        risposta = result.choices[0].message.content

    return render_template("index.html", risposta=risposta, email=email)

if __name__ == "__main__":
    app.run(debug=True)