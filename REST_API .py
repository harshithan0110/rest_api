from flask import Flask, request, jsonify

app = Flask(__name__)

# In-memory data store (dictionary for users)
users = {}

# GET all users
@app.route('/users', methods=['GET'])
def get_users():
    return jsonify(users), 200

# GET user by ID
@app.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    if user_id in users:
        return jsonify({user_id: users[user_id]}), 200
    return jsonify({"error": "User not found"}), 404

# POST - Create new user
@app.route('/users', methods=['POST'])
def create_user():
    data = request.json
    user_id = data.get("id")
    name = data.get("name")

    if user_id in users:
        return jsonify({"error": "User already exists"}), 400
    
    users[user_id] = name
    return jsonify({"message": "User created", "user": {user_id: name}}), 201

# PUT - Update user
@app.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    if user_id not in users:
        return jsonify({"error": "User not found"}), 404
    
    data = request.json
    users[user_id] = data.get("name", users[user_id])
    return jsonify({"message": "User updated", "user": {user_id: users[user_id]}}), 200

# DELETE - Remove user
@app.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    if user_id not in users:
        return jsonify({"error": "User not found"}), 404
    
    del users[user_id]
    return jsonify({"message": "User deleted"}), 200

if __name__ == '__main__':
    app.run(debug=True)
