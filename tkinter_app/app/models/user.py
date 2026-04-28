class User:
    """Model representing a user in the system."""
    
    def __init__(self, id=None, username="", password_hash="", role="", created_at=None):
        self.id = id
        self.username = username
        self.password_hash = password_hash
        self.role = role
        self.created_at = created_at

    @classmethod
    def from_dict(cls, data):
        """Creates a User instance from a dictionary (e.g. database row)."""
        if not data:
            return None
        return cls(
            id=data.get('id'),
            username=data.get('username'),
            password_hash=data.get('password_hash'),
            role=data.get('role'),
            created_at=data.get('created_at')
        )
