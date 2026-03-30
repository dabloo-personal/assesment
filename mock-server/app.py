import json
import os
from flask import Flask, jsonify, request, abort

app = Flask(__name__)

# Load data from local JSON file
DATA_PATH = os.path.join(os.path.dirname(__file__), 'data', 'customers.json')

def get_raw_data():
    if not os.path.exists(DATA_PATH):
        return []
    with open(DATA_PATH, 'r') as f:
        return json.load(f)

@app.route('/api/health', methods=['GET'])
def health():
    return jsonify({"status": "healthy"}), 200

@app.route('/api/customers', methods=['GET'])
def list_customers():
    data = get_raw_data()
    
    # Grab pagination params
    page = request.args.get('page', 1, type=int)
    limit = request.args.get('limit', 10, type=int)
    
    offset = (page - 1) * limit
    paged_items = data[offset : offset + limit]
    
    return jsonify({
        "data": paged_items,
        "total": len(data),
        "page": page,
        "limit": limit
    })

@app.route('/api/customers/<id>', methods=['GET'])
def get_customer_by_id(id):
    customers = get_raw_data()
    match = next((c for c in customers if c['customer_id'] == id), None)
    
    if not match:
        abort(404, description="Customer not found")
        
    return jsonify(match)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
