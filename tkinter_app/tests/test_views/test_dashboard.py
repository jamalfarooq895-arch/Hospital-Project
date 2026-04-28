import unittest
import tkinter as tk
from unittest.mock import patch, MagicMock
from app.views.dashboard import DashboardView

class TestDashboardView(unittest.TestCase):
    def setUp(self):
        self.root = tk.Tk()
        self.controller = MagicMock()
        self.view = DashboardView(self.root, self.controller)
        self.view.pack()

    def tearDown(self):
        self.root.destroy()

    def test_navigation(self):
        self.view.navigate("PatientView")
        self.controller.show_frame.assert_called_with("PatientView")

    @patch('app.services.appointment_service.AppointmentService.get_all_appointments')
    @patch('app.services.doctor_service.DoctorService.get_all_doctors')
    @patch('app.services.patient_service.PatientService.get_all_patients')
    def test_refresh_data(self, mock_patients, mock_doctors, mock_appointments):
        mock_patients.return_value = [MagicMock(), MagicMock()]
        mock_doctors.return_value = [MagicMock()]
        mock_appointments.return_value = []
        
        self.view.refresh_data()
        
        self.assertEqual(self.view.lbl_patients.cget("text"), "2")
        self.assertEqual(self.view.lbl_doctors.cget("text"), "1")
        self.assertEqual(self.view.lbl_appointments.cget("text"), "0")
