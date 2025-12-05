📌 Student Blockchain Management System

A decentralized application (DApp) built using Python + Flask + Blockchain to securely store and manage student records using distributed ledger technology.
This project demonstrates how blockchain can be used for transparency, immutability, and security in academic data management.

🚀 Features

🔐 Blockchain-based record storage

✏️ Add new student records

📄 View entire blockchain (blocks + transactions)

🔎 Record immutability & traceability

⚙️ Custom proof-of-work mechanism

🌐 REST API using Flask

🛡️ Secure hashing using SHA-256

🏗️ Tech Stack
Component	Technology
Backend	Python (Flask)
Blockchain	Custom Blockchain Class
Hashing	SHA-256
APIs	Flask REST routes
Frontend	HTML/CSS/JS (if included)
📁 Project Structure (Sample)
student-blockchain/
│── static/
│── templates/
│── app.py
│── blockchain.py
│── requirements.txt
│── README.md


If your structure is different, I can correct this after you share your folders.

⚙️ How the Blockchain Works
✔ Block Structure

Each block contains:

Index

Timestamp

Student data

Previous hash

Current hash

Nonce

✔ Proof of Work

A simple PoW algorithm ensures:

while hash[:4] != "0000":
    nonce += 1

✔ Immutable Chain

Every block is linked using hashes, preventing tampering.

🚀 How to Run the Project
1. Create Virtual Environment
python -m venv venv


Activate:

Windows:

venv\Scripts\activate


Linux/Mac:

source venv/bin/activate

2. Install Dependencies
pip install -r requirements.txt

3. Run the Flask Server
python app.py


Server will start at:

http://127.0.0.1:5000/

📡 API Endpoints
Method	Endpoint	Description
GET	/	Home page
POST	/add_student	Add new student record
GET	/get_chain	View complete blockchain
GET	/mine_block	Mine a new block