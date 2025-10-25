# project
Secure Chat App with End-to-End Encryption using Python
A private chat application that implements end-to-end encryption (E2EE) using Python.  
Messages are encrypted on the client-side and can only be decrypted by the intended recipient.
#Key Features:
- RSA key generation per user
- AES encryption for messages
- Real-time communication with Flask-SocketIO
- Encrypted messages stored on server
- Messages decrypted only on clients
#Project Structure
e2ee_chat/
│
├── server.py → Flask + SocketIO server
├── client.py → Chat client (Alice/Bob)
├── crypto_utils.py → Encryption helpers (RSA + AES)
│
├── pubkeys/ → auto-created by server (public keys)
├── keys/ → auto-created by clients (private/public PEM)
└── messages.db → auto-created by server (encrypted chat logs)
  1.open command prompt
  2.Create and activate virtual environment
     python -m venv venv
     venv\Scripts\activate
  3.Install dependencies
    pip install flask flask-socketio eventlet cryptography python-socketio requests
#usage:
1. Start the Server
   python server.py
2. Initialize Clients
    alice:
         python client.py init alice
         python client.py upload alice
         python client.py listen alice
    Bob:
         python client.py init bob
         python client.py upload bob
         python client.py listen bob
3. Send Messages
         python client.py send alice bob "Hello Bob, this is a secure message!"
4.Optional: Fetch messages
         python client.py fetch bob
Install websocket-client for full SocketIO support
   pip install websocket-client

Project done by 
Harivignesh K
Paavai engineering college 
26/10/2025

