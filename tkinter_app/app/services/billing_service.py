from app.utils.db import DBConnection
from app.models.billing import Billing

class BillingService:
    """Service handling billing operations."""

    @staticmethod
    def get_all_bills():
        query = "SELECT * FROM billing ORDER BY bill_date DESC"
        results = DBConnection.fetch_all(query)
        return [Billing.from_dict(row) for row in results]

    @staticmethod
    def get_bill_by_id(bill_id):
        query = "SELECT * FROM billing WHERE id = ?"
        result = DBConnection.fetch_one(query, (bill_id,))
        return Billing.from_dict(result) if result else None

    @staticmethod
    def generate_bill(billing: Billing):
        query = """
            INSERT INTO billing (patient_id, appointment_id, consultation_fee, medicine_charges, 
            test_charges, total_amount, status, bill_date)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """
        total = float(billing.consultation_fee) + float(billing.medicine_charges) + float(billing.test_charges)
        params = (billing.patient_id, billing.appointment_id, billing.consultation_fee, 
                  billing.medicine_charges, billing.test_charges, total, billing.status, billing.bill_date)
        return DBConnection.execute_query(query, params)

    @staticmethod
    def update_bill_status(bill_id, status):
        query = "UPDATE billing SET status = ? WHERE id = ?"
        return DBConnection.execute_query(query, (status, bill_id))

    @staticmethod
    def delete_bill(bill_id):
        query = "DELETE FROM billing WHERE id = ?"
        return DBConnection.execute_query(query, (bill_id,))
