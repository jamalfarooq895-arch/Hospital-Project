class MedicalRecord:
    """Model representing a medical record."""
    
    def __init__(self, id=None, patient_id=None, appointment_id=None, 
                 diagnosis="", prescription="", test_results="", record_date=None):
        self.id = id
        self.patient_id = patient_id
        self.appointment_id = appointment_id
        self.diagnosis = diagnosis
        self.prescription = prescription
        self.test_results = test_results
        self.record_date = record_date

    @classmethod
    def from_dict(cls, data):
        """Creates a MedicalRecord instance from a dictionary."""
        if not data:
            return None
        return cls(
            id=data.get('id'),
            patient_id=data.get('patient_id'),
            appointment_id=data.get('appointment_id'),
            diagnosis=data.get('diagnosis'),
            prescription=data.get('prescription'),
            test_results=data.get('test_results'),
            record_date=data.get('record_date')
        )
