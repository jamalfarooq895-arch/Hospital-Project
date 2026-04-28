from app.utils.db import DBConnection
from app.models.doctor import Doctor

class DoctorService:
    """Service handling doctor operations."""

    @staticmethod
    def get_all_doctors():
        query = "SELECT * FROM doctors ORDER BY id DESC"
        results = DBConnection.fetch_all(query)
        return [Doctor.from_dict(row) for row in results]

    @staticmethod
    def get_doctor_by_id(doctor_id):
        query = "SELECT * FROM doctors WHERE id = ?"
        result = DBConnection.fetch_one(query, (doctor_id,))
        return Doctor.from_dict(result) if result else None

    @staticmethod
    def add_doctor(doctor: Doctor):
        query = """
            INSERT INTO doctors (user_id, name, specialization, phone, email, department_id, available_days, timings)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """
        params = (doctor.user_id, doctor.name, doctor.specialization, doctor.phone, 
                  doctor.email, doctor.department_id, doctor.available_days, doctor.timings)
        return DBConnection.execute_query(query, params)

    @staticmethod
    def update_doctor(doctor: Doctor):
        query = """
            UPDATE doctors SET user_id=?, name=?, specialization=?, phone=?, email=?, 
            department_id=?, available_days=?, timings=? WHERE id=?
        """
        params = (doctor.user_id, doctor.name, doctor.specialization, doctor.phone, 
                  doctor.email, doctor.department_id, doctor.available_days, doctor.timings, doctor.id)
        return DBConnection.execute_query(query, params)

    @staticmethod
    def delete_doctor(doctor_id):
        query = "DELETE FROM doctors WHERE id = ?"
        return DBConnection.execute_query(query, (doctor_id,))
