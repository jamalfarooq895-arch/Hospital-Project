class Doctor:
    """Model representing a doctor."""
    
    def __init__(self, id=None, user_id=None, name="", specialization="", 
                 phone="", email="", department_id=None, available_days="", timings=""):
        self.id = id
        self.user_id = user_id
        self.name = name
        self.specialization = specialization
        self.phone = phone
        self.email = email
        self.department_id = department_id
        self.available_days = available_days
        self.timings = timings

    @classmethod
    def from_dict(cls, data):
        """Creates a Doctor instance from a dictionary."""
        if not data:
            return None
        return cls(
            id=data.get('id'),
            user_id=data.get('user_id'),
            name=data.get('name'),
            specialization=data.get('specialization'),
            phone=data.get('phone'),
            email=data.get('email'),
            department_id=data.get('department_id'),
            available_days=data.get('available_days'),
            timings=data.get('timings')
        )
