import unittest
from unittest.mock import patch
from app.services.patient_service import PatientService
from app.models.patient import Patient

class TestPatientService(unittest.TestCase):
    @patch('app.utils.db.DBConnection.execute_query')
    def test_add_patient(self, mock_execute):
        mock_execute.return_value = True
        patient = Patient(name="John Doe", age=30, gender="Male")
        result = PatientService.add_patient(patient)
        self.assertTrue(result)
        mock_execute.assert_called_once()

    @patch('app.utils.db.DBConnection.fetch_all')
    def test_get_all_patients(self, mock_fetch_all):
        mock_fetch_all.return_value = [
            {'id': 1, 'name': 'John Doe'},
            {'id': 2, 'name': 'Jane Doe'}
        ]
        patients = PatientService.get_all_patients()
        self.assertEqual(len(patients), 2)
        self.assertEqual(patients[0].name, 'John Doe')
