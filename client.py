import requests
import json
import sys
from crypto_utils import *

SERVER = "http://localhost:5000"

# --- INIT: generate keys ---
def init_client(name):
    priv, pub = generate_rsa_keys()
    save_rsa_keys(priv, pub, name)
    print(f"Keys generated for {name}")

# --- UPLOAD PUBLIC KEY ---
def upload_key(name):
    with open(f"keys/{name}_public.pem", "r") as f:
        pubkey = f.read()
    resp = requests.post(f"{SERVER}/upload_key", json={"name": name, "pubkey": pubkey})
    print(resp.json())

# --- SEND MESSAGE ---
def send_message(sender, recipient, message):
    # Load recipient public key
    with open(f"pubkeys/{recipient}_public.pem", "rb") as f:
        pubkey = serialization.load_pem_public_key(f.read())
    
    # Generate AES session key
    aes_key = os.urandom(32)
    
    # Encrypt message with AES
    cipher_msg = aes_encrypt(aes_key, message)
    
    # Encrypt AES key with recipient RSA
    encrypted_key = rsa_encrypt(pubkey, aes_key)
    
    # Prepare package
    pkg = json.dumps({
        "enc_key": encrypted_key.hex(),
        "msg": cipher_msg.hex()
    })
    
    resp = requests.post(f"{SERVER}/send_message", json={
        "sender": sender,
        "recipient": recipient,
        "pkg": pkg
    })
    print(resp.json())

# --- LISTEN MESSAGES ---
def listen(name):
    import socketio
    sio = socketio.Client()
    
    @sio.on(f"message_{name}")
    def on_message(data):
        pkg = json.loads(data['pkg'])
        enc_key = bytes.fromhex(pkg['enc_key'])
        cipher_msg = bytes.fromhex(pkg['msg'])
        
        priv = load_rsa_private(name)
        aes_key = rsa_decrypt(priv, enc_key)
        plaintext = aes_decrypt(aes_key, cipher_msg).decode()
        print(f"[{data['sender']}]: {plaintext}")
    
    sio.connect(SERVER)
    print(f"{name} listening for messages...")
    sio.wait()

# --- COMMAND LINE INTERFACE ---
if __name__ == "__main__":
    args = sys.argv[1:]
    if args[0] == "init":
        init_client(args[1])
    elif args[0] == "upload":
        upload_key(args[1])
    elif args[0] == "send":
        send_message(args[1], args[2], args[3])
    elif args[0] == "listen":
        listen(args[1])
    else:
        print("Unknown command")
