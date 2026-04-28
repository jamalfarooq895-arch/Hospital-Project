import bcrypt
from app.utils.db import DBConnection
from app.models.user import User

class AuthService:
    """Service to handle authentication and user management."""

    @staticmethod
    def hash_password(password: str) -> str:
        """Hashes a plaintext password using bcrypt."""
        salt = bcrypt.gensalt()
        hashed = bcrypt.hashpw(password.encode('utf-8'), salt)
        return hashed.decode('utf-8')

    @staticmethod
    def verify_password(password: str, hashed: str) -> bool:
        """Verifies a password against a bcrypt hash."""
        return bcrypt.checkpw(password.encode('utf-8'), hashed.encode('utf-8'))

    @staticmethod
    def authenticate(username, password):
        """Authenticates a user by username and password. Returns User object if successful."""
        query = "SELECT * FROM users WHERE username = ?"
        result = DBConnection.fetch_one(query, (username,))
        
        if result and AuthService.verify_password(password, result['password_hash']):
            return User.from_dict(result)
        return None

    @staticmethod
    def register_user(username, password, role):
        """Registers a new user."""
        hashed_password = AuthService.hash_password(password)
        query = "INSERT INTO users (username, password_hash, role) VALUES (?, ?, ?)"
        params = (username, hashed_password, role)
        return DBConnection.execute_query(query, params)
