import unittest
import tkinter as tk
from unittest.mock import patch, MagicMock
from app.views.billing import BillingView

class TestBillingView(unittest.TestCase):
    def setUp(self):
        self.root = tk.Tk()
        self.controller = MagicMock()
        self.view = BillingView(self.root, self.controller)
        self.view.pack()

    def tearDown(self):
        self.root.destroy()

    @patch('tkinter.messagebox.showerror')
    def test_generate_bill_invalid_amounts(self, mock_error):
        self.view.patient_dict = {"John Doe (ID:1)": 1}
        self.view.cb_patient['values'] = ["John Doe (ID:1)"]
        self.view.cb_patient.set("John Doe (ID:1)")
        self.view.ent_date.insert(0, "2023-10-10")
        
        self.view.ent_consult.delete(0, tk.END)
        self.view.ent_consult.insert(0, "abc")
        
        self.view.generate_bill()
        mock_error.assert_called_once()
