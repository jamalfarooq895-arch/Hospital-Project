import unittest
from unittest.mock import patch
from app.services.auth import AuthService
from app.models.user import User

class TestAuthService(unittest.TestCase):
    def test_hash_password(self):
        pwd = "mypassword123"
        hashed = AuthService.hash_password(pwd)
        self.assertNotEqual(pwd, hashed)
        self.assertTrue(AuthService.verify_password(pwd, hashed))

    @patch('app.utils.db.DBConnection.fetch_one')
    def test_authenticate_success(self, mock_fetch_one):
        # Mocking the DB result
        pwd = "admin"
        hashed = AuthService.hash_password(pwd)
        mock_fetch_one.return_value = {
            'id': 1, 'username': 'admin', 'password_hash': hashed, 'role': 'Admin'
        }
        
        user = AuthService.authenticate("admin", "admin")
        self.assertIsNotNone(user)
        self.assertEqual(user.username, "admin")

    @patch('app.utils.db.DBConnection.fetch_one')
    def test_authenticate_fail(self, mock_fetch_one):
        mock_fetch_one.return_value = None
        user = AuthService.authenticate("admin", "wrongpassword")
        self.assertIsNone(user)
