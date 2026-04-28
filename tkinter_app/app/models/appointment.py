class Appointment:
    """Model representing an appointment."""
    
    def __init__(self, id=None, patient_id=None, doctor_id=None, 
                 appointment_date=None, time_slot="", status="Scheduled", notes=""):
        self.id = id
        self.patient_id = patient_id
        self.doctor_id = doctor_id
        self.appointment_date = appointment_date
        self.time_slot = time_slot
        self.status = status
        self.notes = notes

    @classmethod
    def from_dict(cls, data):
        """Creates an Appointment instance from a dictionary."""
        if not data:
            return None
        return cls(
            id=data.get('id'),
            patient_id=data.get('patient_id'),
            doctor_id=data.get('doctor_id'),
            appointment_date=data.get('appointment_date'),
            time_slot=data.get('time_slot'),
            status=data.get('status'),
            notes=data.get('notes')
        )
