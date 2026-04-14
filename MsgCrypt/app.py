from flask import Flask, render_template, request, redirect
import json
from cryptography.fernet import Fernet

app = Flask(__name__)

# clé de chiffrement (NE CHANGE PAS APRÈS)
key = Fernet.generate_key()
cipher = Fernet(key)

FILE = "messages.json"

def load():
    try:
        with open(FILE, "r") as f:
            return json.load(f)
    except:
        return []

def save(data):
    with open(FILE, "w") as f:
        json.dump(data, f)

@app.route("/")
def home():
    messages = load()

    # déchiffre les messages
    for m in messages:
        m["text"] = cipher.decrypt(m["text"].encode()).decode()

    return render_template("index.html", messages=messages)

@app.route("/send", methods=["POST"])
def send():
    msg = request.form["message"]

    messages = load()
    messages.append({
        "text": cipher.encrypt(msg.encode()).decode()
    })

    save(messages)
    return redirect("/")

app.run()