from flask import Flask
import os

app = Flask(__name__)

@app.route('/')
def home():
    return "Standard Business API v1.0", 200

@app.route('/exploit')
def exploit():
    # This is a forbidden action: Reading the system's sensitive password file
    # Falco will detect this syscall immediately.
    try:
        with open("/etc/shadow", "r") as f:
            _ = f.read()
        return "Critical Data Leaked!", 200
    except:
        return "Access Denied by OS", 403

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)