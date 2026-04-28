class Billing:
    """Model representing a billing record."""
    
    def __init__(self, id=None, patient_id=None, appointment_id=None, 
                 consultation_fee=0, medicine_charges=0, test_charges=0, 
                 total_amount=0, status="Unpaid", bill_date=None):
        self.id = id
        self.patient_id = patient_id
        self.appointment_id = appointment_id
        self.consultation_fee = consultation_fee
        self.medicine_charges = medicine_charges
        self.test_charges = test_charges
        self.total_amount = total_amount
        self.status = status
        self.bill_date = bill_date

    @classmethod
    def from_dict(cls, data):
        """Creates a Billing instance from a dictionary."""
        if not data:
            return None
        return cls(
            id=data.get('id'),
            patient_id=data.get('patient_id'),
            appointment_id=data.get('appointment_id'),
            consultation_fee=data.get('consultation_fee'),
            medicine_charges=data.get('medicine_charges'),
            test_charges=data.get('test_charges'),
            total_amount=data.get('total_amount'),
            status=data.get('status'),
            bill_date=data.get('bill_date')
        )
