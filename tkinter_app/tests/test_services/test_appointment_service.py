import unittest
from unittest.mock import patch
from app.services.appointment_service import AppointmentService
from app.models.appointment import Appointment

class TestAppointmentService(unittest.TestCase):
    @patch('app.utils.db.DBConnection.execute_query')
    def test_add_appointment(self, mock_execute):
        mock_execute.return_value = True
        appt = Appointment(patient_id=1, doctor_id=1, appointment_date="2023-10-10", time_slot="10:00 AM")
        result = AppointmentService.add_appointment(appt)
        self.assertTrue(result)
        mock_execute.assert_called_once()

    @patch('app.utils.db.DBConnection.execute_query')
    def test_cancel_appointment(self, mock_execute):
        mock_execute.return_value = True
        result = AppointmentService.update_appointment_status(1, 'Cancelled')
        self.assertTrue(result)
        mock_execute.assert_called_once()
