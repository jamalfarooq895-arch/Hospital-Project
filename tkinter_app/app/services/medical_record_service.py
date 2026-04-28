from app.utils.db import DBConnection
from app.models.medical_record import MedicalRecord

class MedicalRecordService:
    """Service handling medical records."""

    @staticmethod
    def get_records_by_patient(patient_id):
        query = "SELECT * FROM medical_records WHERE patient_id = ? ORDER BY record_date DESC"
        results = DBConnection.fetch_all(query, (patient_id,))
        return [MedicalRecord.from_dict(row) for row in results]

    @staticmethod
    def add_record(record: MedicalRecord):
        query = """
            INSERT INTO medical_records (patient_id, appointment_id, diagnosis, prescription, test_results, record_date)
            VALUES (?, ?, ?, ?, ?, ?)
        """
        params = (record.patient_id, record.appointment_id, record.diagnosis, 
                  record.prescription, record.test_results, record.record_date)
        return DBConnection.execute_query(query, params)

    @staticmethod
    def update_record(record: MedicalRecord):
        query = """
            UPDATE medical_records SET diagnosis=?, prescription=?, test_results=? WHERE id=?
        """
        params = (record.diagnosis, record.prescription, record.test_results, record.id)
        return DBConnection.execute_query(query, params)

    @staticmethod
    def delete_record(record_id):
        query = "DELETE FROM medical_records WHERE id = ?"
        return DBConnection.execute_query(query, (record_id,))
