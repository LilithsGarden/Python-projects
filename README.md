# Book Collection API

A simple REST API for managing a collection of books, built with Flask and SQLite.

## Features

- Create, Read, Update, Delete books (CRUD operations)
- Filter books by genre
- Persistent SQLite database
- JSON responses for all endpoints

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/books` | Get all books |
| GET | `/books/<id>` | Get a specific book |
| POST | `/books` | Add a new book |
| PUT | `/books/<id>` | Update a book |
| DELETE | `/books/<id>` | Delete a book |
| GET | `/books/filter/by-genre/<genre>` | Filter by genre |

