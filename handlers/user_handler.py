import json
import os

DATA_FILE = "data.json"

def load_users():
    """Load users from the JSON file."""
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def save_users(users):
    """Save users to the JSON file."""
    with open(DATA_FILE, "w") as f:
        json.dump(users, f, indent=2)

def handle_get_users(request):
    """Return all users."""
    users = load_users()
    return 200, users

def handle_get_user_by_id(request, user_id):
    """Return a specific user by ID."""
    users = load_users()
    user = next((u for u in users if str(u["id"]) == str(user_id)), None)
    if user:
        return 200, user
    return 404, {"error": "User not found"}

def handle_create_user(request):
    """Add a new user."""
    if not request.json:
        return 400, {"error": "Invalid JSON body"}
    
    users = load_users()
    new_user = request.json
    # Simple ID generation
    new_id = max([u["id"] for u in users], default=0) + 1
    new_user["id"] = new_id
    
    users.append(new_user)
    save_users(users)
    return 201, new_user

def handle_update_user(request, user_id):
    """Update an existing user."""
    if not request.json:
        return 400, {"error": "Invalid JSON body"}
    
    users = load_users()
    for user in users:
        if str(user["id"]) == str(user_id):
            user.update(request.json)
            user["id"] = int(user_id) # Ensure ID stays correct
            save_users(users)
            return 200, user
            
    return 404, {"error": "User not found"}

def handle_delete_user(request, user_id):
    """Delete a user."""
    users = load_users()
    initial_len = len(users)
    users = [u for u in users if str(u["id"]) != str(user_id)]
    
    if len(users) < initial_len:
        save_users(users)
        return 200, {"message": "User deleted"}
    
    return 404, {"error": "User not found"}
