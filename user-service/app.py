from flask import Flask, jsonify
import datetime

app = Flask(__name__)

# Mock database
users = [
    {"id": 1, "name": "Prasad Sonar", "email": "prasadsonar030@gmail.com", "role": "DevOps Engineer"},
    {"id": 2, "name": "John Doe", "email": "john@example.com", "role": "Developer"},
    {"id": 3, "name": "Jane Smith", "email": "jane@example.com", "role": "SRE Engineer"},
]

@app.route("/")
def home():
    return jsonify({"service": "user-service", "status": "running", "version": "1.0.0"})

@app.route("/health")
def health():
    return jsonify({"status": "healthy", "service": "user-service", "timestamp": str(datetime.datetime.now())})

@app.route("/users")
def get_users():
    return jsonify({"users": users, "count": len(users)})

@app.route("/users/<int:user_id>")
def get_user(user_id):
    user = next((u for u in users if u["id"] == user_id), None)
    if not user:
        return jsonify({"error": "User not found"}), 404
    return jsonify(user)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
