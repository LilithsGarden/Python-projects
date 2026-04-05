from flask import Flask, request, jsonify
from models import db, Book

#Flask app
app = Flask(__name__)

#Database configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///books.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

#Initialize the database with the Flask app
db.init_app(app)

#Create the database tables
with app.app_context():
    db.create_all()
    print("Database tables created.")

#Route to create a new book
@app.route('/')
def home():
    return jsonify({
        'message': 'Welcome to Book Collection API!',
        'endpoints': {
            'GET /books': 'Gett all books',
            'GET /books/<id>': 'Get one book',
            'POST /books': 'Add a new book',
            'PUT /books/<id>': 'Update a book',
            'DELETE /books/<id>': 'Delete a book',
            'GET /books/filter/by-genre/<genre>': 'Filter by genre'
        }
    })

#GET all books
@app.route('/books', methods=['GET'])
def get_books():
    books = Book.query.all() 
    return jsonify([book.to_dict() for book in books])

#GET one book by id
@app.route('/books/<int:book_id>', methods=['GET'])
def get_book(book_id):
    book = Book.query.get(book_id)
    if not book:
        return jsonify({'error': 'Book not found'}), 404
    return jsonify(book.to_dict())

#POST a new book
@app.route('/books', methods=['POST'])
def add_book():
    data = request.get_json()

    #Validate input data
    if not data.get('title') or not data.get('author'):
        return jsonify({'error': 'Title and author are required'}), 400
    
    #Create a new Book
    new_book = Book(
        title=data['title'],
        author=data['author'],
        genre=data.get('genre'),
        year_published=data.get('year_published')
    )

    #save to database
    db.session.add(new_book)
    db.session.commit()

    return jsonify(new_book.to_dict()), 201

#PUT update a book
@app.route('/books/<int:book_id>', methods=['PUT'])
def update_book(book_id):
    book = Book.query.get(book_id)
    if not book:
        return jsonify({'error': 'Book not found'}), 404
    
    data = request.get_json()

    #Update book attributes only if provided
    if 'title' in data:
        book.title = data['title']
    if 'author' in data:
        book.author = data['author']
    if 'genre' in data:
        book.genre = data['genre']
    if 'year_published' in data:
        book.year_published = data['year_published']

        db.session.commit()
    return jsonify(book.to_dict())

#DELETE a book
@app.route('/books/<int:book_id>', methods=['DELETE'])
def delete_book(book_id):
    book = Book.query.get(book_id)
    if not book:
        return jsonify({'error': 'Book not found'}), 404

    db.session.delete(book)
    db.session.commit()
    return jsonify({'message': 'Book deleted successfully'}), 200

#Filter books by genre
@app.route('/books/filter/by-genre/<string:genre>', methods=['GET'])
def filter_by_genre(genre):
    books = Book.query.filter_by(genre=genre).all()
    return jsonify([book.to_dict() for book in books])

if __name__ == '__main__':
    app.run(debug=True, port=5000)