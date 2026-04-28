class Patient:
    """Model representing a patient."""
    
    def __init__(self, id=None, name="", age=None, gender="", cnic="", 
                 phone="", blood_group="", address="", emergency_contact="", registered_at=None):
        self.id = id
        self.name = name
        self.age = age
        self.gender = gender
        self.cnic = cnic
        self.phone = phone
        self.blood_group = blood_group
        self.address = address
        self.emergency_contact = emergency_contact
        self.registered_at = registered_at

    @classmethod
    def from_dict(cls, data):
        """Creates a Patient instance from a dictionary."""
        if not data:
            return None
        return cls(
            id=data.get('id'),
            name=data.get('name'),
            age=data.get('age'),
            gender=data.get('gender'),
            cnic=data.get('cnic'),
            phone=data.get('phone'),
            blood_group=data.get('blood_group'),
            address=data.get('address'),
            emergency_contact=data.get('emergency_contact'),
            registered_at=data.get('registered_at')
        )
