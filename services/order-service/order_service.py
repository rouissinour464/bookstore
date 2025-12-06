
from flask import Flask, request, jsonify
import requests

app = Flask(__name__)
orders = []
BOOK_SERVICE_URL = 'http://book-service:5001'

@app.route('/health')
def health():
    return jsonify({'status': 'ok'})

@app.route('/orders', methods=['GET', 'POST'])
def manage_orders():
    if request.method == 'GET':
        return jsonify(orders)
    data = request.json
    try:
        book_resp = requests.get(f"{BOOK_SERVICE_URL}/books/{data['book_id']}")
        if book_resp.status_code != 200:
            return jsonify({'error': 'Book not found'}), 404
        book = book_resp.json()
        order = {
            'id': len(orders) + 1,
            'customer_name': data['customer_name'],
            'customer_email': data['customer_email'],
            'book_id': data['book_id'],
            'book_title': book['title'],
            'quantity': data['quantity'],
            'total_price': book['price'] * data['quantity'],
            'status': 'pending'
        }
        orders.append(order)
        return jsonify(order), 201
    except:
        return jsonify({'error': 'Book service unavailable'}), 503

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5002)
