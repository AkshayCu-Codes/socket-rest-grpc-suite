from flask import Flask, request, jsonify, render_template_string, redirect, url_for
from models import User
import logging
import re

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

app = Flask(__name__)


users = {}           
socket_messages = []

# ---------------- Validation ----------------
def validate_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def validate_user_data(data, required_fields=None):
    if required_fields is None:
        required_fields = ['name', 'email']
    
    errors = []
    if not data:
        return ["Request body is required"]
    
    for field in required_fields:
        if field not in data or not data[field] or not data[field].strip():
            errors.append(f"'{field}' is required and cannot be empty")
    
    if 'email' in data and data['email'] and not validate_email(data['email']):
        errors.append("Invalid email format")
    
    if 'name' in data and data['name']:
        if len(data['name'].strip()) < 2:
            errors.append("Name must be at least 2 characters long")
        if len(data['name'].strip()) > 100:
            errors.append("Name must be less than 100 characters")
    
    return errors

# ---------------- REST API ----------------
@app.route("/api/users", methods=["GET"])
def get_users():
    try:
        return jsonify([u.to_dict() for u in users.values()])
    except Exception as e:
        logger.error(f"Error getting users: {e}")
        return {"error": "Internal server error"}, 500

@app.route("/api/users/<id>", methods=["GET"])
def get_user(id):
    try:
        user = users.get(id)
        if not user:
            return {"error": "User not found"}, 404
        return user.to_dict()
    except Exception as e:
        logger.error(f"Error getting user {id}: {e}")
        return {"error": "Internal server error"}, 500

@app.route("/api/users", methods=["POST"])
def create_user():
    try:
        data = request.get_json()
        errors = validate_user_data(data)
        if errors:
            return {"error": "Validation failed", "details": errors}, 400
        
        for existing_user in users.values():
            if existing_user.email.lower() == data["email"].lower():
                return {"error": "Email already exists"}, 409
        
        user = User(str(len(users) + 1), data["name"].strip(), data["email"].strip().lower())
        users[user.id] = user
        return user.to_dict(), 201
    except Exception as e:
        logger.error(f"Error creating user: {e}")
        return {"error": "Internal server error"}, 500

@app.route("/api/users/<id>", methods=["PUT"])
def update_user(id):
    try:
        if id not in users:
            return {"error": "User not found"}, 404
        data = request.get_json()
        errors = validate_user_data(data, required_fields=[])
        if errors:
            return {"error": "Validation failed", "details": errors}, 400
        
        if 'email' in data and data['email']:
            email_lower = data['email'].lower()
            for existing_id, existing_user in users.items():
                if existing_id != id and existing_user.email.lower() == email_lower:
                    return {"error": "Email already exists"}, 409
        
        if 'name' in data and data['name']:
            users[id].name = data["name"].strip()
        if 'email' in data and data['email']:
            users[id].email = data["email"].strip().lower()
        
        return users[id].to_dict()
    except Exception as e:
        logger.error(f"Error updating user {id}: {e}")
        return {"error": "Internal server error"}, 500

@app.route("/api/users/<id>", methods=["DELETE"])
def delete_user(id):
    try:
        if id not in users:
            return {"error": "User not found"}, 404
        del users[id]
        return "", 204
    except Exception as e:
        logger.error(f"Error deleting user {id}: {e}")
        return {"error": "Internal server error"}, 500

# ---------------- Socket Messages API ----------------
@app.route("/api/socket_message", methods=["POST"])
def add_socket_message():
    data = request.json
    msg = data.get("message")
    if msg:
        socket_messages.append(msg)
    return {"status": "ok"}, 201


@app.route("/clear_dashboard", methods=["POST"])
def clear_dashboard():
    users.clear()
    socket_messages.clear()
    return redirect(url_for('dashboard'))

# ---------------- Dashboard Page ----------------
@app.route("/")
def dashboard():
    html = """
    <meta http-equiv="refresh" content="2">
    <h1>Lab Dashboard</h1>

    <form action="/clear_dashboard" method="post">
        <button type="submit">Clear Dashboard</button>
    </form>

    <h2>REST Users</h2>
    <ul>
    {% for u in users %}
        <li>{{u.name}} ({{u.email}})</li>
    {% endfor %}
    </ul>

    <h2>Socket Messages</h2>
    <ul>
    {% for msg in messages %}
        <li>{{msg}}</li>
    {% endfor %}
    </ul>
    """
    return render_template_string(html, users=users.values(), messages=socket_messages)

# ---------------- Run Flask ----------------
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002, debug=True)
