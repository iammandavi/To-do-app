from flask import Flask, request, jsonify
from pymongo import MongoClient
import os

app = Flask(__name__)

# -------------------------
# MongoDB connection setup
# -------------------------
MONGO_USER = os.environ.get("MONGO_INITDB_ROOT_USERNAME", "admin")
MONGO_PASS = os.environ.get("MONGO_INITDB_ROOT_PASSWORD", "qwerty")
MONGO_HOST = os.environ.get("MONGO_HOST", "mongo")  # use 'mongo' when running in Docker
MONGO_PORT = int(os.environ.get("MONGO_PORT", 27017))

# Connect to MongoDB
client = MongoClient(f"mongodb://{MONGO_USER}:{MONGO_PASS}@{MONGO_HOST}:{MONGO_PORT}/")
db = client.todo_db        # database
todos = db.todos           # collection

# -------------------------
# Routes
# -------------------------
@app.route('/todos', methods=['GET'])
def get_todos():
    all_todos = list(todos.find({}, {'_id': 0}))  # exclude _id field
    return jsonify(all_todos)

@app.route('/todos', methods=['POST'])
def add_todo():
    data = request.json
    if not data or "task" not in data:
        return jsonify({"msg": "Invalid request, 'task' required"}), 400

    todos.insert_one(data)   # MongoDB automatically creates DB & collection if not exists
    return jsonify({"msg": "Todo added!"}), 201

# -------------------------
# Run app
# -------------------------
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
