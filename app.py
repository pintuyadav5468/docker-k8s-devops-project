from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello from DevOps Dockerized App 🚀"

@app.route("/status")
def status():
    return jsonify({
        "status": "success",
        "service": "my-devops-app",
        "message": "Running inside Docker & Kubernetes"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

