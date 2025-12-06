from flask import Flask, jsonify
app = Flask(__name__)
@app.route('/health')
def health():
    return jsonify({'status': 'ok'})

from flask import Flask, request, jsonify

app = Flask(__name__)
books = []

@app.route('/health')
def health():
    return jsonify({'status': 'ok'})

@app.route('/books', methods=['GET', 'POST'])
def manage_books():
    if request.method == 'GET':
        return jsonify(books)
    data = request.json
    data['id'] = len(books) + 1
    books.append(data)
    return jsonify(data), 201

@app.route('/books/<int:book_id>', methods=['GET', 'PUT', 'DELETE'])
def book_detail(book_id):
    book = next((b for b in books if b['id'] == book_id), None)
    if not book:
        return jsonify({'error': 'Book not found'}), 404
    if request.method == 'GET':
        return jsonify(book)
    elif request.method == 'PUT':
        book.update(request.json)
        return jsonify(book)
    else:
        books.remove(book)
        return '', 204

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)
