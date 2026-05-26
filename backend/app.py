import os
from flask import Flask, request, jsonify
from flask_cors import CORS
from pymongo import MongoClient

app = Flask(__name__)
CORS(app)

mongo_uri = os.environ.get("MONGO_URI", "mongodb://mongodb:27017")
client = MongoClient(mongo_uri)
db = client["wishlist_db"]
wishlist_collection = db["wishlist"]

@app.route('/api/wishlist', methods=['POST'])
def add_to_wishlist():
    try:
        data = request.json
        product_name = data.get('product_name')
        price = data.get('price')
        url = data.get('url', '#')
        
        if not product_name or not price:
            return jsonify({"error": "Nombre y precio requeridos"}), 400
            
        new_item = {
            "product_id": str(wishlist_collection.count_documents({}) + 1),
            "product_name": product_name,
            "price": float(price),
            "url": url
        }
        
        wishlist_collection.insert_one(new_item)
        return jsonify({"message": "Agregado", "product": new_item}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/wishlist', methods=['GET'])
def get_wishlist():
    try:
        items = list(wishlist_collection.find({}, {"_id": 0}))
        return jsonify(items), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)