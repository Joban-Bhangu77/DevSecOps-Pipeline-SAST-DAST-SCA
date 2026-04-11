"""
DevSecOps Demo Flask Application

Purpose:
- Demo app for CI/CD pipeline
- Used for SAST (SonarQube)
- Used for DAST (OWASP ZAP)

⚠️ Contains intentional vulnerabilities for learning
"""

from flask import Flask, request, jsonify
import os

app = Flask(__name__)

# --------------------------------------------------
# ✅ HEALTH CHECK
# --------------------------------------------------
@app.route("/")
def home():
    """Basic health check endpoint"""
    return "DevSecOps Pipeline Running 🚀"


# --------------------------------------------------
# ❌ COMMAND INJECTION (INTENTIONAL)
# --------------------------------------------------
@app.route("/ping")
def ping():
    """
    Example:
    /ping?host=google.com

    ⚠️ Vulnerability:
    User input passed directly to system command
    """
    host = request.args.get("host")
    return os.popen(f"ping -c 1 {host}").read()


# --------------------------------------------------
# ❌ HARD-CODED SECRET (INTENTIONAL)
# --------------------------------------------------
API_KEY = "12345-SECRET-KEY"

@app.route("/secret")
def secret():
    """Exposes sensitive data (bad practice)"""
    return f"My secret key is: {API_KEY}"


# --------------------------------------------------
# ❌ DEBUG INFO LEAK
# --------------------------------------------------
@app.route("/debug")
def debug():
    """Exposes environment variables"""
    return jsonify(dict(os.environ))


# --------------------------------------------------
# 🚀 ENTRY POINT
# --------------------------------------------------
if __name__ == "__main__":
    # Use env variables (secure practice)
    host = os.getenv("FLASK_HOST", "0.0.0.0")
    port = int(os.getenv("FLASK_PORT", 5000))

    app.run(host=host, port=port, debug=True)