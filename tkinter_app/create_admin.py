import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.services.auth import AuthService

def create_default_admin():
    try:
        # Check if admin already exists
        from app.utils.db import DBConnection
        query = "SELECT * FROM users WHERE username = 'admin'"
        existing = DBConnection.fetch_one(query)
        
        if existing:
            print("Admin user already exists! Username: admin, Password: admin")
            return
            
        # Register default admin
        success = AuthService.register_user("admin", "admin", "Admin")
        if success:
            print("Default admin created successfully!")
            print("Username: admin")
            print("Password: admin")
        else:
            print("Failed to create admin user. Check your database connection.")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    create_default_admin()
