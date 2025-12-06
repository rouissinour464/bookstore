
from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

BOOK_SERVICE_URL = 'http://book-service:5001'
ORDER_SERVICE_URL = 'http://order-service:5002'

@app.route('/health', methods=['GET'])
def health():
    """Agrège l'état des services Book et Order."""
    status = {'gateway': 'ok'}
    try:
        status['book_service'] = requests.get(f"{BOOK_SERVICE_URL}/health", timeout=2).json()
    except requests.exceptions.RequestException:
        status['book_service'] = {'status': 'down'}
    try:
        status['order_service'] = requests.get(f"{ORDER_SERVICE_URL}/health", timeout=2).json()
    except requests.exceptions.RequestException:
        status['order_service'] = {'status': 'down'}
    return jsonify(status), 200

@app.route('/api/books', methods=['GET', 'POST'])
def books():
    """Routage vers Book Service."""
    try:
        if request.method == 'GET':
            resp = requests.get(f"{BOOK_SERVICE_URL}/books", timeout=5)
        else:
            resp = requests.post(f"{BOOK_SERVICE_URL}/books", json=request.json, timeout=5)
        return jsonify(resp.json()), resp.status_code
    except requests.exceptions.RequestException:
        return jsonify({'error': 'Book Service unavailable'}), 503

@app.route('/api/orders', methods=['GET', 'POST'])
def orders():
    """Routage vers Order Service."""
    try:
        if request.method == 'GET':
            resp = requests.get(f"{ORDER_SERVICE_URL}/orders", timeout=5)
        else:
            resp = requests.post(f"{ORDER_SERVICE_URL}/orders", json=request.json, timeout=5)
        return jsonify(resp.json()), resp.status_code
    except requests.exceptions.RequestException:
        return jsonify({'error': 'Order Service unavailable'}), 503

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
