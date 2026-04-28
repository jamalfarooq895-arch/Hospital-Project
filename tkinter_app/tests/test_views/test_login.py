import unittest
import tkinter as tk
from unittest.mock import patch, MagicMock
from app.views.login import LoginView
from app.models.user import User

class TestLoginView(unittest.TestCase):
    def setUp(self):
        self.root = tk.Tk()
        self.controller = MagicMock()
        self.view = LoginView(self.root, self.controller)
        self.view.pack()

    def tearDown(self):
        self.root.destroy()

    @patch('app.services.auth.AuthService.authenticate')
    @patch('tkinter.messagebox.showerror')
    def test_login_success(self, mock_showerror, mock_authenticate):
        mock_authenticate.return_value = User(1, 'admin', 'hashed', 'Admin')
        self.view.ent_username.insert(0, 'admin')
        self.view.ent_password.insert(0, 'password')
        self.view.login()
        
        self.assertEqual(self.controller.current_user.username, 'admin')
        self.controller.show_frame.assert_called_with("DashboardView")
        mock_showerror.assert_not_called()

    @patch('app.services.auth.AuthService.authenticate')
    @patch('tkinter.messagebox.showerror')
    def test_login_failure(self, mock_showerror, mock_authenticate):
        mock_authenticate.return_value = None
        self.view.ent_username.insert(0, 'admin')
        self.view.ent_password.insert(0, 'wrong')
        self.view.login()
        
        mock_showerror.assert_called_once()
        self.controller.show_frame.assert_not_called()
