"""
Authentication System for OLAF Platform
Handles user registration, login, password hashing, and session management
"""

import json
import hashlib
import os
from datetime import datetime
from pathlib import Path


class AuthSystem:
    def __init__(self, users_file="users.json"):
        """Initialize authentication system"""
        self.users_file = users_file
        self.users_path = Path(users_file)
        self._ensure_users_file()
    
    def _ensure_users_file(self):
        """Create users file if it doesn't exist"""
        if not self.users_path.exists():
            with open(self.users_file, 'w') as f:
                json.dump({}, f)
    
    def _load_users(self):
        """Load users from JSON file"""
        try:
            with open(self.users_file, 'r') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return {}
    
    def _save_users(self, users):
        """Save users to JSON file"""
        with open(self.users_file, 'w') as f:
            json.dump(users, f, indent=2)
    
    def _hash_password(self, password):
        """Hash password using SHA256"""
        return hashlib.sha256(password.encode()).hexdigest()
    
    def register_user(self, username, email, password):
        """
        Register a new user
        
        Args:
            username: Unique username
            email: User email
            password: Plain text password
            
        Returns:
            tuple: (success: bool, message: str)
        """
        users = self._load_users()
        
        # Validation
        if not username or not email or not password:
            return False, "All fields are required!"
        
        if len(username) < 3:
            return False, "Username must be at least 3 characters!"
        
        if len(password) < 6:
            return False, "Password must be at least 6 characters!"
        
        if '@' not in email or '.' not in email:
            return False, "Invalid email format!"
        
        # Check if username exists
        if username in users:
            return False, "Username already exists!"
        
        # Check if email exists
        for user_data in users.values():
            if user_data.get('email') == email:
                return False, "Email already registered!"
        
        # Create user
        users[username] = {
            'email': email,
            'password_hash': self._hash_password(password),
            'created_at': datetime.now().isoformat(),
            'last_login': None
        }
        
        self._save_users(users)
        return True, "Registration successful! Please login."
    
    def login_user(self, username, password):
        """
        Authenticate user login
        
        Args:
            username: Username
            password: Plain text password
            
        Returns:
            tuple: (success: bool, message: str, user_data: dict or None)
        """
        users = self._load_users()
        
        if not username or not password:
            return False, "Username and password are required!", None
        
        if username not in users:
            return False, "Invalid username or password!", None
        
        user_data = users[username]
        password_hash = self._hash_password(password)
        
        if user_data['password_hash'] != password_hash:
            return False, "Invalid username or password!", None
        
        # Update last login
        user_data['last_login'] = datetime.now().isoformat()
        users[username] = user_data
        self._save_users(users)
        
        return True, "Login successful!", {
            'username': username,
            'email': user_data['email'],
            'created_at': user_data['created_at'],
            'last_login': user_data['last_login']
        }
    
    def user_exists(self, username):
        """Check if username exists"""
        users = self._load_users()
        return username in users
    
    def get_user_info(self, username):
        """Get user information"""
        users = self._load_users()
        if username in users:
            user_data = users[username].copy()
            user_data.pop('password_hash', None)  # Don't return password hash
            user_data['username'] = username
            return user_data
        return None


# Initialize auth system
auth = AuthSystem()
