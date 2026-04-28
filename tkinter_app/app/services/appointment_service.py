from app.utils.db import DBConnection
from app.models.appointment import Appointment

class AppointmentService:
    """Service handling appointment operations."""

    @staticmethod
    def get_all_appointments():
        query = "SELECT * FROM appointments ORDER BY appointment_date DESC, time_slot DESC"
        results = DBConnection.fetch_all(query)
        return [Appointment.from_dict(row) for row in results]

    @staticmethod
    def get_appointments_by_patient(patient_id):
        query = "SELECT * FROM appointments WHERE patient_id = ? ORDER BY appointment_date DESC"
        results = DBConnection.fetch_all(query, (patient_id,))
        return [Appointment.from_dict(row) for row in results]

    @staticmethod
    def add_appointment(appointment: Appointment):
        query = """
            INSERT INTO appointments (patient_id, doctor_id, appointment_date, time_slot, status, notes)
            VALUES (?, ?, ?, ?, ?, ?)
        """
        params = (appointment.patient_id, appointment.doctor_id, appointment.appointment_date, 
                  appointment.time_slot, appointment.status, appointment.notes)
        return DBConnection.execute_query(query, params)

    @staticmethod
    def update_appointment_status(appointment_id, status):
        query = "UPDATE appointments SET status = ? WHERE id = ?"
        return DBConnection.execute_query(query, (status, appointment_id))

    @staticmethod
    def delete_appointment(appointment_id):
        query = "DELETE FROM appointments WHERE id = ?"
        return DBConnection.execute_query(query, (appointment_id,))
