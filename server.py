from flask import Flask, request, jsonify
from flask_socketio import SocketIO
import os
import sqlite3

app = Flask(__name__)
socketio = SocketIO(app, cors_allowed_origins="*")

# Ensure directories exist
os.makedirs("pubkeys", exist_ok=True)

# Initialize DB
conn = sqlite3.connect("messages.db", check_same_thread=False)
c = conn.cursor()
c.execute("""CREATE TABLE IF NOT EXISTS messages (
                sender TEXT, recipient TEXT, pkg BLOB
            )""")
conn.commit()

# --- ROUTES ---
@app.route("/upload_key", methods=["POST"])
def upload_key():
    data = request.get_json()
    name = data['name']
    pubkey = data['pubkey'].encode()
    with open(f"pubkeys/{name}_public.pem", "wb") as f:
        f.write(pubkey)
    return jsonify({"status": "success"})

@app.route("/send_message", methods=["POST"])
def send_message():
    data = request.get_json()
    sender = data['sender']
    recipient = data['recipient']
    pkg = data['pkg'].encode()
    
    # Save message in DB
    c.execute("INSERT INTO messages (sender, recipient, pkg) VALUES (?, ?, ?)", (sender, recipient, pkg))
    conn.commit()
    
    # Emit to recipient
    socketio.emit(f"message_{recipient}", data)
    return jsonify({"status": "sent"})

# --- SOCKETIO EVENT ---
@socketio.on('connect')
def connect():
    print("Client connected")

if __name__ == "__main__":
    print("Server running at http://localhost:5000")
    socketio.run(app, host="0.0.0.0", port=5000)
