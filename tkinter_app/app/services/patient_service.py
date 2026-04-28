from app.utils.db import DBConnection
from app.models.patient import Patient

class PatientService:
    """Service handling patient operations."""

    @staticmethod
    def get_all_patients():
        query = "SELECT * FROM patients ORDER BY id DESC"
        results = DBConnection.fetch_all(query)
        return [Patient.from_dict(row) for row in results]

    @staticmethod
    def search_patients(search_term):
        query = "SELECT * FROM patients WHERE name LIKE ? OR cnic LIKE ?"
        params = (f"%{search_term}%", f"%{search_term}%")
        results = DBConnection.fetch_all(query, params)
        return [Patient.from_dict(row) for row in results]

    @staticmethod
    def get_patient_by_id(patient_id):
        query = "SELECT * FROM patients WHERE id = ?"
        result = DBConnection.fetch_one(query, (patient_id,))
        return Patient.from_dict(result) if result else None

    @staticmethod
    def add_patient(patient: Patient):
        query = """
            INSERT INTO patients (name, age, gender, cnic, phone, blood_group, address, emergency_contact)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """
        params = (patient.name, patient.age, patient.gender, patient.cnic, 
                  patient.phone, patient.blood_group, patient.address, patient.emergency_contact)
        return DBConnection.execute_query(query, params)

    @staticmethod
    def update_patient(patient: Patient):
        query = """
            UPDATE patients SET name=?, age=?, gender=?, cnic=?, phone=?, 
            blood_group=?, address=?, emergency_contact=? WHERE id=?
        """
        params = (patient.name, patient.age, patient.gender, patient.cnic, 
                  patient.phone, patient.blood_group, patient.address, patient.emergency_contact, patient.id)
        return DBConnection.execute_query(query, params)

    @staticmethod
    def delete_patient(patient_id):
        query = "DELETE FROM patients WHERE id = ?"
        return DBConnection.execute_query(query, (patient_id,))
