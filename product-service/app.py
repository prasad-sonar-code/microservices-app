from flask import Flask, jsonify
import datetime

app = Flask(__name__)

# Mock database
products = [
    {"id": 1, "name": "AWS Course", "price": 999, "category": "Cloud", "stock": 50},
    {"id": 2, "name": "Docker Masterclass", "price": 799, "category": "DevOps", "stock": 30},
    {"id": 3, "name": "Kubernetes Guide", "price": 1299, "category": "DevOps", "stock": 25},
    {"id": 4, "name": "Python Bootcamp", "price": 599, "category": "Programming", "stock": 100},
    {"id": 5, "name": "Terraform Handbook", "price": 899, "category": "IaC", "stock": 40},
]

@app.route("/")
def home():
    return jsonify({"service": "product-service", "status": "running", "version": "1.0.0"})

@app.route("/health")
def health():
    return jsonify({"status": "healthy", "service": "product-service", "timestamp": str(datetime.datetime.now())})

@app.route("/products")
def get_products():
    return jsonify({"products": products, "count": len(products)})

@app.route("/products/<int:product_id>")
def get_product(product_id):
    product = next((p for p in products if p["id"] == product_id), None)
    if not product:
        return jsonify({"error": "Product not found"}), 404
    return jsonify(product)

@app.route("/products/category/<category>")
def get_by_category(category):
    filtered = [p for p in products if p["category"].lower() == category.lower()]
    return jsonify({"category": category, "products": filtered, "count": len(filtered)})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002)
