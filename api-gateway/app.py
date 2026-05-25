from flask import Flask, jsonify, request
import requests
import datetime

app = Flask(__name__)

USER_SERVICE = "http://user-service:5001"
PRODUCT_SERVICE = "http://product-service:5002"

@app.route("/")
def home():
    return jsonify({
        "service": "api-gateway",
        "status": "running",
        "version": "1.0.0",
        "routes": {
            "/users": "User Service",
            "/products": "Product Service",
            "/health": "Gateway Health",
            "/services/health": "All Services Health"
        }
    })

@app.route("/health")
def health():
    return jsonify({"status": "healthy", "service": "api-gateway", "timestamp": str(datetime.datetime.now())})

@app.route("/services/health")
def services_health():
    results = {}
    try:
        r = requests.get(f"{USER_SERVICE}/health", timeout=3)
        results["user-service"] = r.json()
    except:
        results["user-service"] = {"status": "unreachable"}

    try:
        r = requests.get(f"{PRODUCT_SERVICE}/health", timeout=3)
        results["product-service"] = r.json()
    except:
        results["product-service"] = {"status": "unreachable"}

    results["api-gateway"] = {"status": "healthy"}
    return jsonify(results)

@app.route("/users")
def get_users():
    try:
        r = requests.get(f"{USER_SERVICE}/users", timeout=3)
        return jsonify(r.json())
    except:
        return jsonify({"error": "User service unavailable"}), 503

@app.route("/users/<int:user_id>")
def get_user(user_id):
    try:
        r = requests.get(f"{USER_SERVICE}/users/{user_id}", timeout=3)
        return jsonify(r.json()), r.status_code
    except:
        return jsonify({"error": "User service unavailable"}), 503

@app.route("/products")
def get_products():
    try:
        r = requests.get(f"{PRODUCT_SERVICE}/products", timeout=3)
        return jsonify(r.json())
    except:
        return jsonify({"error": "Product service unavailable"}), 503

@app.route("/products/<int:product_id>")
def get_product(product_id):
    try:
        r = requests.get(f"{PRODUCT_SERVICE}/products/{product_id}", timeout=3)
        return jsonify(r.json()), r.status_code
    except:
        return jsonify({"error": "Product service unavailable"}), 503

@app.route("/products/category/<category>")
def get_by_category(category):
    try:
        r = requests.get(f"{PRODUCT_SERVICE}/products/category/{category}", timeout=3)
        return jsonify(r.json())
    except:
        return jsonify({"error": "Product service unavailable"}), 503

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
