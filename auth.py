import json
import os
import hashlib
from datetime import datetime

class AuthSystem:
    def __init__(self):
        self.users_file = "data/users.json"
        self.current_user = None
        self.ensure_data_folder()

    def ensure_data_folder(self):
        if not os.path.exists("data"):
            os.makedirs("data")
        if not os.path.exists(self.users_file):
            with open(self.users_file, 'w') as f:
                json.dump({}, f)

    def hash_password(self, password):
        return hashlib.sha256(password.encode()).hexdigest()

    def sign_up(self, username, password, email):
        try:
            with open(self.users_file, 'r') as f:
                users = json.load(f)
            if username in users:
                return False, "Username already exists!"
            users[username] = {
                "password": self.hash_password(password),
                "email": email,
                "created_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "trips": []
            }
            with open(self.users_file, 'w') as f:
                json.dump(users, f, indent=4)
            return True, "Account created successfully!"
        except Exception as e:
            return False, f"Error: {str(e)}"

    def login(self, username, password):
        try:
            with open(self.users_file, 'r') as f:
                users = json.load(f)
            if username not in users:
                return False, "Username not found!"
            if users[username]["password"] == self.hash_password(password):
                self.current_user = username
                return True, "Login successful!"
            else:
                return False, "Invalid password!"
        except Exception as e:
            return False, f"Error: {str(e)}"

    def get_current_user(self):
        return self.current_user

    def logout(self):
        self.current_user = None
